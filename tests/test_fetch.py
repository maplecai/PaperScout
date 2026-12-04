import json
import unittest
from pathlib import Path
from unittest.mock import Mock, patch

import fetch
import notify
import rank
import requests
import yaml


class ArxivAffiliationTests(unittest.TestCase):
    def test_optional_affiliations_stay_paired_with_author(self):
        for affiliations in ("<arxiv:affiliation>Institute A</arxiv:affiliation><arxiv:affiliation>Institute B</arxiv:affiliation>", ""):
            with self.subTest(affiliations=affiliations):
                xml = f'''<feed xmlns="http://www.w3.org/2005/Atom" xmlns:arxiv="http://arxiv.org/schemas/atom">
                  <totalResults xmlns="http://a9.com/-/spec/opensearch/1.1/">1</totalResults>
                  <entry><id>https://arxiv.org/abs/2611.00001v1</id>
                  <title>Test paper</title><summary>Abstract</summary><published>2026-11-08T00:00:00Z</published>
                  <author><name>Alice</name>{affiliations}</author>
                  <author><name>Bob</name></author></entry></feed>'''
                with patch.object(fetch, "_get_backoff", return_value=Mock(text=xml)):
                    papers = fetch.fetch_arxiv({}, 3, end_date="2026-11-09")
                self.assertEqual(len(papers), 1)
                paper = papers[0]
                self.assertEqual(paper["authors"], ["Alice", "Bob"])
                md = notify.build_report_md(papers, "2026-11-09")
                if affiliations:
                    self.assertEqual(paper["corr_author"], "Alice")
                    self.assertEqual(paper["corr_affiliation"], "Institute A; Institute B")
                    self.assertIn("末位带机构信息的作者：Alice", md)
                    self.assertNotIn("通讯作者", md)
                else:
                    self.assertEqual(paper["corr_author"], "")
                    self.assertEqual(paper["corr_affiliation"], "")
                    self.assertIn("机构：当前 API 未提供机构信息", md)


def feed(entries, total):
    return '<feed xmlns="http://www.w3.org/2005/Atom"><totalResults xmlns="http://a9.com/-/spec/opensearch/1.1/">' + str(total) + '</totalResults>' + ''.join(
        f'<entry><id>https://arxiv.org/abs/{pid}v1</id><title>Test</title><summary>DNA</summary><published>{date}</published></entry>'
        for pid, date in entries
    ) + '</feed>'


class ArxivRecoveryTests(unittest.TestCase):
    def test_pagination_and_exact_window(self):
        pages = [feed([('2611.00001', '2026-11-02T00:00:00Z')], 3),
                 feed([('2611.03806', '2026-11-02T19:00:07Z'),
                       ('2611.00003', '2026-11-03T00:00:00Z')], 3)]
        starts = []
        def get(url, *, params, label):
            starts.append(params['start'])
            self.assertIn('submittedDate:[202611020000 TO 202611030000]', params['search_query'])
            return Mock(text=pages.pop(0))
        with patch.object(fetch, '_get_backoff', side_effect=get), patch('fetch.time.sleep') as sleep:
            papers = fetch.fetch_arxiv({}, 0, '2026-11-02')
        self.assertEqual(starts, [0, 1])
        self.assertEqual([p['arxiv_id'] for p in papers], ['2611.00001', '2611.03806'])
        sleep.assert_called_once_with(3)

    def test_partial_fetch_failure_is_reported_not_silently_complete(self):
        with (
            patch('fetch.fetch_pubmed', return_value=[]),
            patch('fetch.fetch_biorxiv', return_value=[]),
            patch('fetch._get_backoff', side_effect=[Mock(text=feed([('2611.00001', '2026-11-02T00:00:00Z')], 2)), requests.HTTPError('429')]),
            patch('fetch.time.sleep'),
        ):
            papers, errors = fetch.fetch_all({}, 0, '2026-11-02')
        self.assertEqual(papers, [])
        self.assertEqual(errors, ['arxiv: 429'])

    def test_arxiv_retries_obey_spacing_and_retry_after(self):
        limited = Mock(status_code=429, headers={'Retry-After': '8'})
        ok = Mock(status_code=200)
        with patch('fetch.requests.get', side_effect=[limited, ok]), patch('fetch.time.sleep') as sleep:
            self.assertIs(fetch._get_backoff(fetch.ARXIV_BASE), ok)
        sleep.assert_called_once_with(8)

    def test_bend2_passes_existing_prefilter(self):
        root = Path(__file__).resolve().parents[1]
        paper = json.loads((root / 'tests/fixtures/bend2.json').read_text(encoding='utf-8'))
        cfg = yaml.safe_load((root / 'config.yaml').read_text(encoding='utf-8'))
        profile = dict(cfg['profile'], tracked_authors=cfg['tracked_authors'])
        self.assertEqual(len(rank.keyword_prefilter([paper], profile, cfg['ranking']['keyword_prefilter_threshold'])), 1)
