# Cloud & DevOps Portfolio Index

A curated index of the core Cloud, Kubernetes, Infrastructure as Code, CI/CD, and Observability repositories maintained by [Tayyab Masood](https://github.com/tayyabmasood911).

![Portfolio Architecture](docs/architecture.svg)

---

## Core End-to-End Repositories

These seven repositories connect into one complete DevOps workflow — from AWS networking and Kubernetes infrastructure to application delivery and monitoring:

| Layer | Repository | Focus |
| :--- | :--- | :--- |
| **1. Network** | [terraform-aws-production-vpc](https://github.com/tayyabmasood911/terraform-aws-production-vpc) | Multi-AZ AWS VPC module with public/private subnets, IGW, NAT gateways, route tables, flow logs, gateway endpoints, remote-state example, and `examples/complete/`. |
| **2. Cluster** | [terraform-aws-eks-production-cluster](https://github.com/tayyabmasood911/terraform-aws-eks-production-cluster) | AWS EKS cluster module with IAM roles, KMS secrets encryption, OIDC/IRSA provider, managed node group, add-ons, and example wired to the VPC module. |
| **3. Workloads** | [kubernetes-microservices-manifests](https://github.com/tayyabmasood911/kubernetes-microservices-manifests) | Kustomize `base` and `dev` / `staging` / `production` overlays with Deployment, Service, Ingress, HPA, PDB, ResourceQuota, probes, securityContext, and NetworkPolicy. |
| **4. GitOps** | [argocd-gitops-multienv-template](https://github.com/tayyabmasood911/argocd-gitops-multienv-template) | Argo CD `ApplicationSet` and `AppProject` with a Helm chart and environment values for `dev`, `staging`, and `production`. |
| **5. CI/CD Blueprint** | [cloud-devops-cicd-blueprint](https://github.com/tayyabmasood911/cloud-devops-cicd-blueprint) | Sample Python web app with tests, multi-stage Dockerfile, Terraform networking, Kubernetes manifests, and GitHub Actions CI/CD workflow. |
| **6. Monitoring** | [prometheus-grafana-monitoring-stack](https://github.com/tayyabmasood911/prometheus-grafana-monitoring-stack) | Docker Compose stack with Prometheus, Grafana (auto-provisioned datasource and dashboard), Alertmanager, node-exporter, cAdvisor, and alert rules. |
| **7. App Pipeline** | [python-aws-cicd-pipeline](https://github.com/tayyabmasood911/python-aws-cicd-pipeline) | Flask app served with gunicorn, pytest suite, Dockerfile, Kubernetes manifests, GitHub Actions CI, and parameterized AWS CodeBuild config. |

> **Note:** These repositories contain reference templates, infrastructure modules, and automated validation tests (YAML/JSON parsing, Terraform format/validate, Kustomize/Helm rendering, pytest). Not every configuration has been deployed against a live cloud account or production cluster.

---

## Validation

```bash
make test
```

Runs `pytest tests/test_validation.py -v` to verify required files, markdown structure, SVG presence, and absence of placeholder/broken links.

---

## Security & Disclosure

See [SECURITY.md](SECURITY.md) for responsible disclosure details.

---

## Contact

- **GitHub:** [github.com/tayyabmasood911](https://github.com/tayyabmasood911)
- **LinkedIn:** [linkedin.com/in/tayyabmasood911](https://www.linkedin.com/in/tayyabmasood911)
- **Email:** [tayyabmasood911@gmail.com](mailto:tayyabmasood911@gmail.com)

---

## License

Released under the [MIT License](LICENSE).
