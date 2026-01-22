# ArgoCD Demo Project

Un projet de démonstration GitOps complet utilisant **ArgoCD** et **Kubernetes** avec déploiement multi-environnements via **Kustomize**.

## Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│                      GitHub Repository                          │
│  ┌─────────────┐  ┌─────────────┐  ┌─────────────────────────┐ │
│  │    app/     │  │    k8s/     │  │        argocd/          │ │
│  │  (Source)   │  │ (Manifests) │  │   (Applications)        │ │
│  └─────────────┘  └─────────────┘  └─────────────────────────┘ │
└─────────────────────────────────────────────────────────────────┘
                              │
                              ▼ GitOps Sync
┌─────────────────────────────────────────────────────────────────┐
│                    Kubernetes Cluster                           │
│  ┌─────────────────────────────────────────────────────────┐   │
│  │                  ArgoCD (namespace: argocd)             │   │
│  │  ┌──────────────┐ ┌──────────────┐ ┌──────────────┐    │   │
│  │  │  App: dev    │ │ App: staging │ │  App: prod   │    │   │
│  │  │ (auto-sync)  │ │   (manual)   │ │   (manual)   │    │   │
│  │  └──────────────┘ └──────────────┘ └──────────────┘    │   │
│  └─────────────────────────────────────────────────────────┘   │
│                              │                                  │
│  ┌───────────────┐  ┌───────────────┐  ┌───────────────┐       │
│  │  Namespace:   │  │  Namespace:   │  │  Namespace:   │       │
│  │     dev       │  │    staging    │  │     prod      │       │
│  │  (1 replica)  │  │  (2 replicas) │  │  (3 replicas) │       │
│  └───────────────┘  └───────────────┘  └───────────────┘       │
└─────────────────────────────────────────────────────────────────┘
```

## Fonctionnalités ArgoCD Démontrées

| Fonctionnalité | Description | Environnement |
|----------------|-------------|---------------|
| **Auto-Sync** | Synchronisation automatique avec Git | Dev |
| **Self-Heal** | Réparation automatique des dérives | Dev |
| **Sync Manuel** | Approbation requise pour déployer | Staging, Prod |
| **Sync Waves** | Ordre de déploiement (ConfigMap → Service → Deployment) | Tous |
| **Health Checks** | Probes Kubernetes (liveness/readiness) | Tous |
| **Rollback** | Retour à une version précédente | Tous |
| **AppProject** | Restrictions RBAC par projet | Tous |
| **Kustomize** | Overlays multi-environnements | Tous |

## Structure du Projet

```
example_argocd/
├── README.md                    # Ce fichier
├── app/                         # Application source
│   ├── Dockerfile              # Image Docker multi-stage
│   ├── server.py               # API Flask
│   └── requirements.txt        # Dépendances Python
├── k8s/                        # Manifests Kubernetes
│   ├── base/                   # Configuration de base
│   │   ├── kustomization.yaml
│   │   ├── deployment.yaml
│   │   ├── service.yaml
│   │   └── configmap.yaml
│   └── overlays/               # Environnements
│       ├── dev/                # 1 replica, auto-sync
│       ├── staging/            # 2 replicas, sync manuel
│       └── prod/               # 3 replicas, sync manuel
└── argocd/                     # Définitions ArgoCD
    ├── project.yaml            # AppProject avec RBAC
    └── apps/                   # Applications
        ├── dev.yaml
        ├── staging.yaml
        └── prod.yaml
```

## Prérequis

Avant de commencer, installez les outils suivants :

### 1. Docker

Téléchargez et installez Docker Desktop :
- **Windows/Mac** : https://docs.docker.com/get-docker/
- **Linux** :
```bash
curl -fsSL https://get.docker.com -o get-docker.sh
sudo sh get-docker.sh
```

### 2. Minikube

**Windows (PowerShell en administrateur)** :
```powershell
winget install minikube
```

**macOS** :
```bash
brew install minikube
```

**Linux** :
```bash
curl -LO https://storage.googleapis.com/minikube/releases/latest/minikube-linux-amd64
sudo install minikube-linux-amd64 /usr/local/bin/minikube
rm minikube-linux-amd64
```

### 3. kubectl

**Windows (PowerShell en administrateur)** :
```powershell
winget install Kubernetes.kubectl
```

**macOS** :
```bash
brew install kubectl
```

**Linux** :
```bash
curl -LO "https://dl.k8s.io/release/$(curl -L -s https://dl.k8s.io/release/stable.txt)/bin/linux/amd64/kubectl"
sudo install -o root -g root -m 0755 kubectl /usr/local/bin/kubectl
rm kubectl
```

### 4. Vérifier les installations

```bash
docker --version
minikube version
kubectl version --client
```

---

## Installation Étape par Étape

### Étape 1 : Cloner le repository

```bash
git clone https://github.com/VOTRE_USERNAME/example_argocd.git
cd example_argocd
```

### Étape 2 : Configurer l'URL du repository

Modifiez l'URL du repository GitHub dans les fichiers ArgoCD.

**Linux/macOS** :
```bash
sed -i 's/VOTRE_USERNAME/votre-username-github/g' argocd/apps/*.yaml
```

**Windows (PowerShell)** :
```powershell
(Get-Content argocd/apps/dev.yaml) -replace 'VOTRE_USERNAME', 'votre-username-github' | Set-Content argocd/apps/dev.yaml
(Get-Content argocd/apps/staging.yaml) -replace 'VOTRE_USERNAME', 'votre-username-github' | Set-Content argocd/apps/staging.yaml
(Get-Content argocd/apps/prod.yaml) -replace 'VOTRE_USERNAME', 'votre-username-github' | Set-Content argocd/apps/prod.yaml
```

**Ou manuellement** : Ouvrez les fichiers `argocd/apps/dev.yaml`, `staging.yaml` et `prod.yaml` et remplacez `VOTRE_USERNAME` par votre nom d'utilisateur GitHub.

### Étape 3 : Démarrer le cluster Minikube

```bash
minikube start -p argocd-demo --driver=docker --cpus=2 --memory=4096
```

Vérifiez que le cluster est démarré :
```bash
minikube status -p argocd-demo
```

Résultat attendu :
```
argocd-demo
type: Control Plane
host: Running
kubelet: Running
apiserver: Running
kubeconfig: Configured
```

### Étape 4 : Configurer kubectl

```bash
kubectl config use-context argocd-demo
```

Vérifiez la connexion au cluster :
```bash
kubectl get nodes
```

### Étape 5 : Créer le namespace ArgoCD

```bash
kubectl create namespace argocd
```

### Étape 6 : Installer ArgoCD

```bash
kubectl apply -n argocd -f https://raw.githubusercontent.com/argoproj/argo-cd/stable/manifests/install.yaml
```

### Étape 7 : Attendre que ArgoCD soit prêt

Vérifiez le statut des pods :
```bash
kubectl get pods -n argocd -w
```

Attendez que tous les pods soient en état `Running` (environ 2-3 minutes).

Ou utilisez cette commande pour attendre automatiquement :
```bash
kubectl wait --for=condition=available --timeout=300s deployment/argocd-server -n argocd
```

### Étape 8 : Récupérer le mot de passe admin

**Linux/macOS** :
```bash
kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}" | base64 -d
```

**Windows (PowerShell)** :
```powershell
$encoded = kubectl -n argocd get secret argocd-initial-admin-secret -o jsonpath="{.data.password}"
[System.Text.Encoding]::UTF8.GetString([System.Convert]::FromBase64String($encoded))
```

**Notez ce mot de passe**, vous en aurez besoin pour vous connecter.

### Étape 9 : Accéder à l'interface ArgoCD

Ouvrez un **nouveau terminal** et exécutez :
```bash
kubectl port-forward svc/argocd-server -n argocd 8080:443
```

Laissez ce terminal ouvert.

Ouvrez votre navigateur et allez sur : **https://localhost:8080**

> **Note** : Acceptez l'avertissement de certificat auto-signé.

Connectez-vous avec :
- **Username** : `admin`
- **Password** : Le mot de passe récupéré à l'étape 8

### Étape 10 : Appliquer le projet ArgoCD

```bash
kubectl apply -f argocd/project.yaml
```

### Étape 11 : Déployer les applications

```bash
kubectl apply -f argocd/apps/dev.yaml
kubectl apply -f argocd/apps/staging.yaml
kubectl apply -f argocd/apps/prod.yaml
```

### Étape 12 : Vérifier dans l'interface ArgoCD

Retournez sur https://localhost:8080 et vous devriez voir les 3 applications :
- `argocd-demo-dev` (auto-sync activé)
- `argocd-demo-staging` (sync manuel)
- `argocd-demo-prod` (sync manuel)

---

## Démonstrations

### Demo 1 : Synchronisation Automatique (Dev)

L'environnement `dev` est configuré avec auto-sync. Toute modification pushée sur Git sera automatiquement déployée.

```bash
# 1. Modifier le nombre de replicas dans k8s/overlays/dev/deployment-patch.yaml
# 2. Commiter et pusher
git add .
git commit -m "Update dev replicas"
git push

# 3. Observer la synchronisation automatique dans l'UI ArgoCD
```

### Demo 2 : Self-Heal

ArgoCD répare automatiquement les dérives de configuration.

```bash
# 1. Modifier manuellement un deployment
kubectl scale deployment argocd-demo -n dev --replicas=5

# 2. Observer qu'ArgoCD le remet à la valeur définie dans Git (1 replica)
kubectl get pods -n dev -w
```

### Demo 3 : Synchronisation Manuelle (Staging/Prod)

Dans l'interface ArgoCD :
1. Cliquez sur l'application `argocd-demo-staging`
2. Cliquez sur le bouton **"Sync"**
3. Confirmez en cliquant sur **"Synchronize"**

Répétez pour `argocd-demo-prod`.

### Demo 4 : Rollback

Dans l'interface ArgoCD :
1. Cliquez sur l'application
2. Cliquez sur **"History and Rollback"**
3. Sélectionnez une version précédente
4. Cliquez sur **"Rollback"**

### Demo 5 : Sync Waves

Les ressources sont déployées dans l'ordre suivant grâce aux annotations `argocd.argoproj.io/sync-wave` :

1. **Wave -1** : Namespace
2. **Wave 0** : ConfigMap
3. **Wave 1** : Service
4. **Wave 2** : Deployment

---

## Commandes Minikube Utiles

```bash
# Vérifier le statut du cluster
minikube status -p argocd-demo

# Arrêter le cluster (sans le supprimer)
minikube stop -p argocd-demo

# Redémarrer le cluster
minikube start -p argocd-demo

# Ouvrir le dashboard Kubernetes
minikube dashboard -p argocd-demo

# Voir les logs du cluster
minikube logs -p argocd-demo
```

---

## CLI ArgoCD (Optionnel)

### Installation

**macOS** :
```bash
brew install argocd
```

**Linux** :
```bash
curl -sSL -o argocd https://github.com/argoproj/argo-cd/releases/latest/download/argocd-linux-amd64
chmod +x argocd
sudo mv argocd /usr/local/bin/
```

**Windows** :
```powershell
# Télécharger depuis https://github.com/argoproj/argo-cd/releases
# Ajouter au PATH
```

### Utilisation

```bash
# Connexion (avec port-forward actif sur 8080)
argocd login localhost:8080 --username admin --password <PASSWORD> --insecure

# Commandes utiles
argocd app list                          # Liste des applications
argocd app get argocd-demo-dev           # Détails d'une application
argocd app sync argocd-demo-dev          # Synchroniser
argocd app diff argocd-demo-dev          # Voir les différences
argocd app history argocd-demo-dev       # Historique
argocd app rollback argocd-demo-dev 1    # Rollback vers la révision 1
```

---

## Différences entre Environnements

| Aspect | Dev | Staging | Prod |
|--------|-----|---------|------|
| Replicas | 1 | 2 | 3 |
| CPU Request | 25m | 50m | 100m |
| CPU Limit | 50m | 100m | 200m |
| Memory Request | 32Mi | 64Mi | 128Mi |
| Memory Limit | 64Mi | 128Mi | 256Mi |
| Auto-Sync | ✅ Oui | ❌ Non | ❌ Non |
| Self-Heal | ✅ Oui | ❌ Non | ❌ Non |
| Service Type | ClusterIP | ClusterIP | LoadBalancer |

---

## Nettoyage

### Supprimer les applications ArgoCD

```bash
kubectl delete -f argocd/apps/
kubectl delete -f argocd/project.yaml
```

### Arrêter le cluster (sans le supprimer)

```bash
minikube stop -p argocd-demo
```

### Supprimer complètement le cluster

```bash
minikube delete -p argocd-demo
```

---

## Personnalisation

### Utiliser votre propre image Docker

1. Construire et pusher l'image :

```bash
cd app
docker build -t votre-registry/argocd-demo:v1.0.0 .
docker push votre-registry/argocd-demo:v1.0.0
```

2. Modifier l'image dans les overlays Kustomize :

```yaml
# k8s/overlays/dev/deployment-patch.yaml
spec:
  template:
    spec:
      containers:
        - name: argocd-demo
          image: votre-registry/argocd-demo:v1.0.0
```

### Ajouter un nouvel environnement

1. Créer un nouveau dossier overlay :
```bash
cp -r k8s/overlays/dev k8s/overlays/qa
```

2. Modifier les fichiers selon vos besoins (`kustomization.yaml`, `namespace.yaml`, patches)

3. Créer une nouvelle Application ArgoCD :
```bash
cp argocd/apps/dev.yaml argocd/apps/qa.yaml
```

4. Modifier le nom, namespace et path dans le nouveau fichier

---

## Dépannage

### ArgoCD ne démarre pas

```bash
# Vérifier les pods
kubectl get pods -n argocd

# Voir les logs d'un pod
kubectl logs -n argocd deployment/argocd-server
```

### Impossible de se connecter à ArgoCD

```bash
# Vérifier que le port-forward est actif
# Relancer si nécessaire :
kubectl port-forward svc/argocd-server -n argocd 8080:443
```

### Application en état "OutOfSync"

1. Vérifiez que l'URL du repository est correcte dans les fichiers `argocd/apps/*.yaml`
2. Vérifiez que le repository est public ou que les credentials sont configurés
3. Cliquez sur "Sync" dans l'interface ArgoCD

### Minikube ne démarre pas

```bash
# Supprimer et recréer le cluster
minikube delete -p argocd-demo
minikube start -p argocd-demo --driver=docker --cpus=2 --memory=4096
```

---

## Ressources Utiles

- [Documentation ArgoCD](https://argo-cd.readthedocs.io/)
- [Documentation Kustomize](https://kustomize.io/)
- [Minikube Documentation](https://minikube.sigs.k8s.io/docs/)
- [GitOps avec ArgoCD - Best Practices](https://argo-cd.readthedocs.io/en/stable/user-guide/best_practices/)

---

## Licence

MIT License - Libre d'utilisation pour vos projets portfolio.
