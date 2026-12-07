# hello-app

A small Python/Flask app for learning **Docker → Kubernetes → CI/CD**.

| Route     | Returns                                          |
|-----------|--------------------------------------------------|
| `/`       | greeting, app version, and the container/pod name |
| `/health` | `{"status": "ok"}` (used by Kubernetes probes)    |

## Run locally
```bash
pip install -r requirements.txt
python app.py            # http://localhost:5000
python -m pytest -v      # run tests
```

## Run with Docker
```bash
docker build -t hello-app:v2 .
docker run -d --name myapp2 -p 5001:5000 -e GREETING=Hi hello-app:v2
# http://localhost:5001
```

## Run on Kubernetes (Docker Desktop)
```bash
kubectl apply -f k8s/
kubectl get pods          # 3 replicas
# http://localhost:30080
kubectl delete -f k8s/    # clean up
```

## CI/CD (GitHub Actions)
On every push to `main`, `.github/workflows/ci-cd.yml`:
1. runs the tests with pytest
2. builds the Docker image
3. pushes it to `ghcr.io/<owner>/hello-app:latest`

Pull requests run the tests and build only, without pushing.
