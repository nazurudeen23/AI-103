"""Unit tests for Lab 01 Foundry setup check (runs offline with zero Azure cost)."""

import os
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from foundry_setup_check import FoundryConfig, load_config, run_local_check  # noqa: E402


class TestFoundrySetupCheck(unittest.TestCase):
    def test_load_config_defaults(self) -> None:
        with patch.dict(os.environ, {}, clear=True):
            cfg = load_config()
            self.assertTrue(cfg.project_endpoint.startswith("https://"))
            self.assertEqual(cfg.model_deployment, "gpt-4o-mini")

    def test_load_config_rejects_insecure_endpoint(self) -> None:
        with self.assertRaises(ValueError):
            load_config(endpoint_override="http://insecure.example.com")

    def test_load_config_rejects_empty_model(self) -> None:
        with patch.dict(os.environ, {"MODEL_DEPLOYMENT_NAME": "   "}, clear=True):
            with self.assertRaises(ValueError):
                load_config()

    def test_run_local_check(self) -> None:
        cfg = FoundryConfig(
            project_endpoint="https://demo.services.ai.azure.com/api/projects/p1",
            model_deployment="gpt-4o-mini",
        )
        res = run_local_check(cfg)
        self.assertEqual(res["mode"], "local")
        self.assertIn("gpt-4o-mini", res["deployments"])


if __name__ == "__main__":
    unittest.main()
