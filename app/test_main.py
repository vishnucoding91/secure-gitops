import unittest

from main import route


class RouteTest(unittest.TestCase):
    def test_health(self):
        self.assertEqual(route("/healthz")[0], 200)

    def test_unknown(self):
        self.assertEqual(route("/nope")[0], 404)
