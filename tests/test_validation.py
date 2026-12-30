from pathlib import Path
import xml.etree.ElementTree as ET

ROOT = Path(__file__).resolve().parent.parent

CORE_REPOS = [
    "terraform-aws-production-vpc",
    "terraform-aws-eks-production-cluster",
    "kubernetes-microservices-manifests",
    "argocd-gitops-multienv-template",
    "cloud-devops-cicd-blueprint",
    "prometheus-grafana-monitoring-stack",
    "python-aws-cicd-pipeline",
]

REMOVED_OR_HYPED = [
    "99.999%",
    "showcase-projects/cloud-devops-cicd-blueprint",
    "modern-react-app",
    "AWS Certified Solutions Architect",
]


def test_required_files_exist():
    for rel in ["README.md", "LICENSE", "SECURITY.md", "Makefile", "docs/architecture.svg"]:
        assert (ROOT / rel).is_file(), f"Missing required file: {rel}"


def test_copied_blueprint_removed():
    assert not (ROOT / "showcase-projects" / "cloud-devops-cicd-blueprint").exists()


def test_fake_healthcheck_removed():
    assert not (ROOT / "scripts" / "healthcheck.sh").exists()


def test_architecture_svg_is_valid_xml():
    ET.parse(ROOT / "docs" / "architecture.svg")


def test_readme_lists_core_repos_and_avoids_overclaims():
    text = (ROOT / "README.md").read_text(encoding="utf-8")
    for repo in CORE_REPOS:
        assert repo in text, f"README missing core repo: {repo}"
    for term in REMOVED_OR_HYPED:
        assert term not in text, f"README still contains removed/unverified text: {term}"
