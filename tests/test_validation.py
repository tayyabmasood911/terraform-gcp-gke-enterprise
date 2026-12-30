import os
import unittest


class TestComponentIntegrity(unittest.TestCase):
    def test_readme_exists(self):
        self.assertTrue(os.path.exists("README.md"), "README.md must be present")

    def test_makefile_exists(self):
        self.assertTrue(os.path.exists("Makefile"), "Makefile must be present")

    def test_ci_workflow_exists(self):
        self.assertTrue(os.path.exists(".github/workflows/ci.yml"), "CI workflow must be present")

    def test_backend_example_exists(self):
        self.assertTrue(os.path.exists("backend.tf.example"), "backend.tf.example must be present")

    def test_environment_template_exists(self):
        self.assertTrue(os.path.exists("config/production.env.example"), "Env template must be present")

    def test_gitattributes_exists(self):
        self.assertTrue(os.path.exists(".gitattributes"), ".gitattributes must be present")

    def test_security_policy_exists(self):
        self.assertTrue(os.path.exists("SECURITY.md"), "SECURITY.md must be present")

    def test_architecture_svg_exists(self):
        self.assertTrue(os.path.exists("docs/architecture.svg"), "docs/architecture.svg must be present")
        with open("docs/architecture.svg", "r", encoding="utf-8") as f:
            content = f.read()
            self.assertIn("#ffffff", content, "Architecture SVG must have strict white background")
            self.assertIn("<svg", content, "Valid SVG root element required")

    def test_gcp_gke_manifests(self):
        manifests = [
            "versions.tf",
            "providers.tf",
            "variables.tf",
            "main.tf",
            "cluster.tf",
            "node_pool.tf",
            "workload_identity.tf",
            "outputs.tf",
        ]
        for m in manifests:
            self.assertTrue(os.path.exists(m), f"Manifest {m} must be present")
            with open(m, "r", encoding="utf-8") as f:
                self.assertGreater(len(f.read().strip()), 0, f"Manifest {m} must not be empty")

    def test_gke_cluster_hardening(self):
        with open("cluster.tf", "r", encoding="utf-8") as f:
            content = f.read()
        self.assertIn("enable_shielded_nodes = true", content, "Use valid enable_shielded_nodes attribute")
        self.assertNotIn('shielded_nodes {', content, "Legacy/invalid shielded_nodes block must not be used")
        self.assertNotIn('"0.0.0.0/0"', content, "Control plane must not allow unrestricted 0.0.0.0/0 access")


if __name__ == "__main__":
    unittest.main()
