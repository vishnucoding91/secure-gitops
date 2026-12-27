# Secure GitOps on Kubernetes

Push code -> GitHub Actions tests, builds and scans -> image goes to GHCR -> Argo CD deploys it.

## Setup
Needs Docker, kind, kubectl and git.

1. Replace GITHUB_USER (lowercase) in chart/values.yaml and argocd/app.yaml.
2. Create a public GitHub repo named secure-gitops and push this folder.
3. Wait for the Actions run to pass, then make the package public in GitHub.
4. Create the cluster and install the tools:

```
kind create cluster --name gitops
kubectl create namespace argocd
kubectl apply -n argocd --server-side -f https://raw.githubusercontent.com/argoproj/argo-cd/v2.13.3/manifests/install.yaml
kubectl apply -f https://raw.githubusercontent.com/open-policy-agent/gatekeeper/v3.17.1/deploy/gatekeeper.yaml
kubectl -n gatekeeper-system rollout status deploy/gatekeeper-controller-manager
kubectl apply -f policy/template.yaml
kubectl wait --for=condition=established crd/k8srequirenonroot.constraints.gatekeeper.sh --timeout=60s
kubectl apply -f policy/constraint.yaml
kubectl apply -f argocd/app.yaml
```

## Check it works
```
kubectl -n demo get pods
kubectl -n demo port-forward svc/demo 8080:80
kubectl -n demo run bad --image=nginx   # should be rejected
```
If the wait command says the CRD is not found, run it again after a few seconds.

## Next
Alerts, then Terraform for EKS or AKS.
## results
![grafana dashboard](grafana.png)
![gatekeeper blocking a root container]
(gatekeeper.png)
