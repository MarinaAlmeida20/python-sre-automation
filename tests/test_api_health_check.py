import unittest
from unittest.mock import patch, Mock

import requests

from api_health_check import check_api


class TestAPIHealthCheck(unittest.TestCase):

    @patch("api_health_check.requests.get")
    def test_api_healthy(self, mock_get):
        mock_response = Mock()
        mock_get.return_value = mock_response

        self.assertEqual(check_api("https://example.com/health"), 0)
        mock_response.raise_for_status.assert_called_once()

    @patch("api_health_check.requests.get")
    def test_api_timeout(self, mock_get):
        mock_get.side_effect = requests.exceptions.Timeout

        self.assertEqual(check_api("https://example.com/health"), 2)

    @patch("api_health_check.requests.get")
    def test_api_connection_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.ConnectionError

        self.assertEqual(check_api("https://example.com/health"), 2)

    @patch("api_health_check.requests.get")
    def test_api_http_error(self, mock_get):
        mock_response = Mock()
        mock_response.raise_for_status.side_effect = requests.exceptions.HTTPError
        mock_get.return_value = mock_response

        self.assertEqual(check_api("https://example.com/health"), 1)

    @patch("api_health_check.requests.get")
    def test_api_generic_request_error(self, mock_get):
        mock_get.side_effect = requests.exceptions.RequestException

        self.assertEqual(check_api("https://example.com/health"), 2)


if __name__ == "__main__":
    unittest.main()
