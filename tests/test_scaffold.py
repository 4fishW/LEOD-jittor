import unittest

from leod_jittor import __version__
from leod_jittor.utils.config import load_config


class ScaffoldTest(unittest.TestCase):
    def test_version_is_defined(self):
        self.assertTrue(__version__)

    def test_gen1_config_loads(self):
        config = load_config("configs/gen1_supervised.yaml")
        self.assertEqual(config["dataset"]["name"], "gen1")
        self.assertEqual(config["model"]["name"], "rnndet")


if __name__ == "__main__":
    unittest.main()
