# DevOps Capstone: End-to-End Automation Platform

A Flask app delivered through Git, GitHub Actions CI/CD, Docker, Kubernetes (kind), Ansible, Prometheus/Grafana monitoring, Trivy security scanning and rolling deployments with rollback.

## Structure
- `src/` Flask app (with /health and /metrics endpoints)
- `tests/` pytest tests
- `Dockerfile` non-root container image
- `wheels/` pre-downloaded Python packages (used because of network limits during Docker builds)
- `.github/workflows/ci.yml` test, build, Trivy scan, push to GHCR
- `k8s/` Deployment (3 replicas, probes, resource limits) and Service
- `ansible/site.yml` automated cluster creation and deployment
- `logs/sample.log` sample application logs

## How to run (GitHub Codespaces)
1. Tests: `pip install -r requirements.txt && pytest -v`
2. Build image: `docker build -t devops-app:v1 .`
3. Deploy everything: `pip install ansible-core && ansible-playbook ansible/site.yml`
4. Access the app: `kubectl port-forward svc/devops-app 8080:80` then `curl localhost:8080`
5. Monitoring: `helm install prometheus prometheus-community/prometheus -n monitoring` and `helm install grafana grafana/grafana -n monitoring`
6. Rolling update: `kubectl set image deployment/devops-app app=devops-app:v2`
7. Rollback: `kubectl rollout undo deployment/devops-app`

## Security
Non-root container, Trivy image scan in the pipeline, no secrets in code (the built-in GITHUB_TOKEN is used for the registry), resource limits and no privilege escalation in Kubernetes.
