# SmartKYC — Le Badge de Confiance du B2B Africain

## 📋 Aperçu du Projet

SmartKYC est une solution B2B qui transforme les **données de ventes réelles Genuka** en badge de confiance vérifiable, permettant aux marchands d'obtenir du crédit commercial.

### 🎯 Problème Résolu

* 77% des PME camerounaises n'ont pas accès au crédit
* Manque de données fiables sur l'activité réelle des commerçants
* Délais de vérification trop longs (**7–10 jours**)

### 💡 Notre Solution

* **Intégration Totale Genuka** : OAuth2 + API temps réel
* **TrustScore (0–1000)** : Basé sur ventes, clients et historique
* **Badge + QR Code** : Preuve de solvabilité instantanée

---

## 🏗️ Architecture

```
smartkyc/
├── backend/                         # FastAPI + Python 3.11
│   ├── app/
│   │   ├── api/                     # Endpoints REST
│   │   ├── models/                  # SQLAlchemy models (MySQL)
│   │   ├── services/                # Business logic
│   │   │   ├── genuka_client.py     # 🔥 CŒUR DU SYSTÈME (API Réelle)
│   │   │   ├── trustscore_calculator.py
│   │   │   └── ...
│   │   └── utils/                   # Helpers (OCR, JWT, etc.)
│   ├── Dockerfile
│   └── requirements.txt
│
├── frontend/                        # React 18 + TypeScript + Vite
│   ├── src/
│   │   ├── pages/                   # Login, Dashboard, Badge
│   │   └── api/                     # Axios Client
│   ├── Dockerfile
│   └── package.json
│
├── database/
│   └── init.sql                     # Schéma MySQL
```

---

## 🚀 Installation

### Prérequis
- Docker & Docker Compose (recommandé)
- Python 3.11+
- Node.js 18+
- MySQL

### Lancement avec Docker (Théorique)

```bash
docker-compose up --build
```

### Lancement Manuel

#### Backend

1.  Aller dans le dossier `backend` :
    ```bash
    cd backend
    ```
2.  Créer un environnement virtuel :
    ```bash
    python -m venv venv
    source venv/bin/activate  # Sur Windows: venv\Scripts\activate
    ```
3.  Installer les dépendances :
    ```bash
    pip install -r requirements.txt
    ```
4.  Configurer `.env` (à la racine du projet ou dans backend) :
    ```env
    GENUKA_CLIENT_ID=019aeb8b-cfbe-72a3-bb28-b54c537d7d4a
    GENUKA_CLIENT_SECRET=Votre_Secret_Client
    DATABASE_URL=mysql+pymysql://user:password@localhost:3306/smartkyc
    ```
5.  Lancer le serveur :
    ```bash
    uvicorn app.main:app --reload
    ```

#### Frontend

1.  Aller dans le dossier `frontend` :
    ```bash
    cd frontend
    ```
2.  Installer les dépendances :
    ```bash
    npm install
    ```
3.  Lancer le serveur de développement :
    ```bash
    npm run dev
    ```
    > Le frontend sera accessible sur http://localhost:3000

---

## 🔗 Intégration Genuka

Le projet utilise l'API Genuka pour récupérer les données réelles des commerçants.

- **Authentification** : OAuth2 Flow (`authorization_code`).
- **Données** : Orders, Customers.
- **Scope** : `company.read`, `orders.read`, `customers.read`.

### Points clés du code
- `backend/app/services/genuka_client.py` : Client API Genuka.
- `backend/app/services/trustscore_calculator.py` : Logique de calcul du score.
- `backend/app/api/endpoints.py` : Routes API (OAuth callback, calcul score).
