import unittest
import copy
from unittest.mock import patch

import main
import rank


class DryRunTests(unittest.TestCase):
    def test_arxiv_recovery_survives_llm_failure_or_candidate_cap(self):
        for failed in (True, False):
            state = {"seen": {}, "runs": [], "arxiv_retry_from": "2026-11-02T00:00:00"}
            papers = [{"id": f"arxiv:{i}", "source": "arxiv", "_kw_score": 1.0} for i in range(101)]
            ranked = [{**p, "_rank": {**rank._placeholder_rank(p), "_failed": failed}} for p in papers[:100]]
            with (
                self.subTest(failed=failed),
                patch('sys.argv', ['main.py', '--end-date', '2026-12-04', '--no-notify']),
                patch('main.load_state', return_value=state),
                patch('main.fetch.fetch_all', return_value=(papers, [])),
                patch('main.rank.keyword_prefilter', return_value=papers),
                patch('main.LLMClient'),
                patch('main.rank.llm_rank', return_value=ranked),
                patch('main.rank.select_top', return_value=[]),
                patch('main.notify.send_empty_notice'),
                patch('main.save_state') as save,
            ):
                self.assertEqual(main.main(), 1 if failed else 0)
            self.assertEqual(state['arxiv_retry_from'], '2026-11-02T00:00:00')
            save.assert_called()
            self.assertEqual(len(state['seen']), 0 if failed else 100)

    def test_arxiv_outage_remembers_window_until_success(self):
        state = {"seen": {}, "runs": []}
        saved = []
        def save(value):
            saved.append(copy.deepcopy(value))
        for day, errors in [('2026-11-03', ['arxiv: 429']),
                            ('2026-11-15', ['arxiv: 429']),
                            ('2026-11-16', [])]:
            with (
                patch('sys.argv', ['main.py', '--end-date', day, '--no-notify']),
                patch('main.load_state', return_value=state),
                patch('main.fetch.fetch_all', return_value=([], errors)) as fetch_all,
                patch('main.save_state', side_effect=save),
                patch('main.notify.send_empty_notice'),
            ):
                self.assertEqual(main.main(), 0)
                if day == '2026-11-16':
                    self.assertEqual(fetch_all.call_args.args[0]['_arxiv_retry_from'], '2026-10-31T00:00:00')
                else:
                    self.assertEqual(state['arxiv_retry_from'], '2026-10-31T00:00:00')
        self.assertNotIn('arxiv_retry_from', state)
        self.assertEqual(len(saved), 2)
        self.assertEqual(state['seen'], {})

    def test_empty_fetch_has_no_side_effects(self):
        for errors in ([], ["fetch failed"]):
            for flags in (["--dry-run"], ["--dry-run", "--no-notify"]):
                with (
                    self.subTest(errors=errors, flags=flags),
                    patch("sys.argv", ["main.py", *flags]),
                    patch("main.fetch.fetch_all", return_value=([], errors)),
                    patch("main.notify.send_empty_notice") as notice,
                    patch("main.save_state") as save,
                    patch("main.LLMClient") as llm,
                ):
                    self.assertEqual(main.main(), 0)
                    notice.assert_not_called()
                    save.assert_not_called()
                    llm.assert_not_called()

    def test_all_llm_failures_do_not_send_empty_email_or_mark_seen(self):
        paper = {"id": "test:1", "source": "pubmed", "_kw_score": 1.0}
        ranked = [{**paper, "_rank": rank._placeholder_rank(paper)}]
        with (
            patch("sys.argv", ["main.py"]),
            patch("main.fetch.fetch_all", return_value=([paper], [])),
            patch("main.load_state", return_value={"seen": {}, "runs": []}),
            patch("main.rank.keyword_prefilter", return_value=[paper]),
            patch("main.LLMClient"),
            patch("main.rank.llm_rank", return_value=ranked),
            patch("main.notify.send_empty_notice") as notice,
            patch("main.notify.send_email") as email,
            patch("main.save_state") as save,
        ):
            self.assertEqual(main.main(), 1)
            notice.assert_not_called()
            email.assert_not_called()
            save.assert_not_called()

    def test_test_notify_sends_only_email_and_reports_failure(self):
        for papers in ([], [{"id": "test:1"}]):
            for sent in (True, False):
                with (
                    self.subTest(papers=papers, sent=sent),
                    patch("sys.argv", ["main.py", "--test-notify", "--date", "2026-10-04"]),
                    patch("main.notify.load_report", return_value=(papers, "report", "2026-10-04")) as load,
                    patch("main.notify.send_email", return_value=sent) as email,
                ):
                    self.assertEqual(main.main(), 0 if sent else 1)
                    load.assert_called_once_with("2026-10-04")
                    email.assert_called_once_with("report", "2026-10-04", len(papers))


if __name__ == "__main__":
    unittest.main()
