GenAI Qualité Lab — README
Fait par : ICHOU Aymane
Dans le cadre du Master 2 BD 
Mini-projet : IA Générative
  
Ce dépôt regroupe l'ensemble du code, des données intermédiaires, des modèles,
des résultats et du rapport réalisés dans le cadre du projet GenAI Quality Lab
(catégorie "Bottle" du dataset public MVTec AD).


-----STRUCTURE DES DOSSIERS ET FICHIERS----


- app/
  Code source de l'application web développée avec Streamlit. Permet de
  consulter les données, sélectionner l'un des modèles entraînés (Scénario A
  ou Scénario B), soumettre une image, visualiser le score de reconstruction,
  la décision finale (normale / anormale) et exporter un rapport PDF.
  
- app/echantillon_test/ 
  Lot d'image permettant de tester l'analyse d'image de l'application 
  
- model/
  Poids sauvegardés des modèles entraînés (notamment le modèle génératif
  vae_v3_best.pth ainsi que les autoencodeurs convolutionnels des scénarios
  A et B).

- notebooks/
  Notebooks Google Colab retraçant l'ensemble de la démarche expérimentale :
    * GenAI_QL_Ntbk_1 : exploration, préparation, visualisation des données
      et vérification des masques ground_truth.
    * GenAI_QL_Ntbk_2_VAE_et_ModelDiffussion : protocole expérimental,
      découpage stratifié Train/Val/Test, choix et configuration du VAE et
      de Stable Diffusion Inpainting.
    * GenAI_QL_Ntbk_3_Scenario_Detection_Anomalie : entraînement et
      évaluation comparative des autoencodeurs (Scénario A vs Scénario B).

- partitions/
  Fichiers CSV figeant le découpage stratifié anti-fuite de données
  (SEED = 42) : train.csv (209 images), validation.csv (20 images) et
  test.csv (63 images).

- reports/
  Fichiers CSV issus de l'exploration initiale des données :
  bottle_manifest.csv, bottle_image_metadata.csv et bottle_distribution.csv.

- results/
  Résultats, métriques d'évaluation (Accuracy, Precision, Recall, F1-score,
  ROC-AUC, Average Precision, matrices de confusion) et graphiques générés.

- sujet/
  Dossier contenant l'énoncé officiel et le cahier des charges du mini-projet.

- Rapport_GenAI_Quality_Lab_...D.pdf
  Rapport technique final présentant la problématique, le jeu de données,
  la méthodologie, les résultats comparatifs, l'application, les limites et  la conclusion.


