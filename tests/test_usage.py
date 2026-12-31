import os
import unittest
from unittest.mock import Mock, patch

import llm
import notify


class UsageTests(unittest.TestCase):
    @patch.dict(os.environ, OPENAI_MODEL="gpt-6.2-sol", OPENAI_API_KEY="test",
                OPENAI_BASE_URL="https://api.openai.com/v1")
    def test_cached_and_missing_usage(self):
        client = llm.LLMClient()
        response = Mock(status_code=200)
        client.session = Mock()
        client.session.post.return_value = response
        data = {"choices": [{"message": {"content": "[]"}}]}
        response.json.return_value = data
        client.chat_json("system", "user")
        self.assertIn("未知", client.usage_summary())
        data["usage"] = {"prompt_tokens": 2000, "completion_tokens": 100,
                         "prompt_tokens_details": {"cached_tokens": 1000}}
        for _ in range(2):
            client.chat_json("system", "user")
        html = notify.render_report_html(notify.usage_footer(client.usage_summary()))
        self.assertIn("$0.0062", html)
        self.assertIn("2/3", html)
        self.assertIn('href="https://platform.openai.com/usage"', html)
