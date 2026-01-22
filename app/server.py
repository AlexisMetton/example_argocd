"""
ArgoCD Demo Application
Une application Flask simple pour démontrer les fonctionnalités ArgoCD.
"""

import os
from flask import Flask, jsonify

app = Flask(__name__)

# Configuration depuis les variables d'environnement
APP_VERSION = os.getenv("APP_VERSION", "1.0.0")
ENVIRONMENT = os.getenv("ENVIRONMENT", "development")
POD_NAME = os.getenv("POD_NAME", "unknown")
POD_NAMESPACE = os.getenv("POD_NAMESPACE", "unknown")


@app.route("/")
def home():
    """Page d'accueil affichant l'environnement actuel."""
    return jsonify({
        "message": f"Bienvenue sur l'application ArgoCD Demo!",
        "environment": ENVIRONMENT,
        "version": APP_VERSION
    })


@app.route("/health")
def health():
    """Endpoint de health check pour Kubernetes."""
    return jsonify({
        "status": "healthy",
        "environment": ENVIRONMENT
    }), 200


@app.route("/ready")
def ready():
    """Endpoint de readiness check pour Kubernetes."""
    return jsonify({
        "status": "ready",
        "environment": ENVIRONMENT
    }), 200


@app.route("/info")
def info():
    """Retourne les informations complètes sur l'application."""
    return jsonify({
        "application": "argocd-demo",
        "version": APP_VERSION,
        "environment": ENVIRONMENT,
        "pod": {
            "name": POD_NAME,
            "namespace": POD_NAMESPACE
        },
        "features": [
            "GitOps avec ArgoCD",
            "Multi-environnements (dev/staging/prod)",
            "Kustomize overlays",
            "Health checks Kubernetes",
            "Auto-sync et Self-heal"
        ]
    })


if __name__ == "__main__":
    port = int(os.getenv("PORT", 5000))
    app.run(host="0.0.0.0", port=port)
