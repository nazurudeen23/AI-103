"""Unit tests for Lab 02 Foundry Deployment Planner."""

import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from deployment_planner import DeploymentRequest, plan_deployment  # noqa: E402


class TestDeploymentPlanner(unittest.TestCase):
    def test_ptu_for_strict_sla_steady_load(self) -> None:
        req = DeploymentRequest("high", "global", True, True, 100, 1000)
        res = plan_deployment(req)
        self.assertIn("PTU", str(res["deployment_tier"]))
        self.assertEqual(res["estimated_tpm"], 100000)

    def test_eu_data_zone(self) -> None:
        req = DeploymentRequest("low", "eu_data_zone", False, False, 50, 400)
        res = plan_deployment(req)
        self.assertEqual(res["deployment_tier"], "Data Zone Standard (EU)")
        self.assertIn("SLM", str(res["model_class"]))

    def test_invalid_residency_raises(self) -> None:
        req = DeploymentRequest("low", "mars_zone", False, False, 10, 100)
        with self.assertRaises(ValueError):
            plan_deployment(req)

    def test_non_positive_rpm_raises(self) -> None:
        req = DeploymentRequest("low", "global", False, False, 0, 100)
        with self.assertRaises(ValueError):
            plan_deployment(req)


if __name__ == "__main__":
    unittest.main()
