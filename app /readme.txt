Projet réalisé en monôme par Aymane ICHOU, M2 BD 

Architecture du projet

GenAI_Quality_Lab/
│
├── app.py
├── config.py
│
├── models/
│   ├── __init__.py
│   └── autoencoder.py
│
├── services/
│   ├── __init__.py
│   ├── model_loader.py
│   ├── detector.py
│   ├── dataset.py
│   └── report.py
│
├── pages/
│   ├── __init__.py
│   ├── dataset_page.py
│   └── detection_page.py
│
├── saved_models/
│   ├── anomaly_detector_real_only.pth
│   ├── anomaly_detector_real_vae.pth
│   └── experiment_results.pth
│
├── partitions/
│   ├── train.csv
│   ├── validation.csv
│   └── test.csv
│
├── data/
│   └── bottle/
│       ├── train/
│       ├── test/
│       └── validation/
│
├── requirements.txt
└── README.md


Rôle des principaux fichiers


app.py : Point d'entrée de l'application Streamlit

config.py : Configuration des chemins, modèles et transformations

models/autoencoder.py : Architecture de l'autoencodeur convolutionnel

services/model_loader.py :  Chargement des modèles et des seuils

services/detector.py : Calcul du score et classification des anomalies

services/dataset.py : Chargement et préparation des partitions

services/report.py : Génération des rapports PDF

pages/dataset_page.py : Interface d'exploration du dataset

pages/detection_page.py : Interface de détection d'anomalies

data : Images du dataset

----------Execution ---------------

Placez-vous à la racine du dossier GenAI_Quality_Lab

Créer un environnement virtuel : 
python -m venv venv

et puis le lancer : 
source venv/bin/activate

installer toutes les dépendances : 
pip install -r requirements.txt	

Une fois fini : 
streamlit run app.py

---------- Fonctionnalités -------------

Premier onglet : Exploration du dataset
Cette interface permet de :

- Sélectionner une partition (train, validation ou test).
- Visualiser le nombre total d'images.
- Consulter la répartition entre images normales et défectueuses.
- Filtrer les images par catégorie.
- Afficher les images du dataset.

Deuxième onglet : Détection d'anomalies
Cette interface permet de :

- Sélectionner le modèle à utiliser (Scénario A ou Scénario B).
- Importer une image depuis son ordinateur.
- Calculer son score d'anomalie.
- Obtenir une décision : normale ou anormale.
- Visualiser le résultat de la détection.
- Générer et télécharger un rapport PDF contenant l'image analysée, le score, le seuil et la décision.

