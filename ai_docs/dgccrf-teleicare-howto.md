# DGCCRF TéléIcare — Process notification compléments alimentaires

> Référence pour `regulatory-auditor` et `product-formulator`.

## Vue d'ensemble

TéléIcare est le portail officiel français pour déclarer un complément alimentaire
avant sa mise sur le marché. **Obligatoire** depuis 2014 pour tout produit
commercialisé en France.

- URL : https://teleicare.dgccrf.bercy.gouv.fr/
- Coût : **gratuit**
- Délai d'instruction DGCCRF : **2 mois**
- Tu peux commencer à vendre **dès la soumission** (sauf refus dans les 2 mois)

## Conditions préalables

1. **Représentant légal en UE** (obligatoire pour entité non-UE)
   - Pour Zanetti Advisory LLC (US) : utiliser E-CrossStu GmbH ou tout
     distributeur UE comme représentant déclaré
2. **Formulation finalisée** et conforme :
   - Plantes uniquement issues de l'Arrêté du 24 juin 2014
   - Vitamines/minéraux respectant DJR EFSA
   - Aucune substance interdite (black cohosh, etc.)
3. **Étiquetage prêt à imprimer** :
   - Conforme INCO 1169/2011
   - Allégations uniquement EFSA-autorisées (voir `efsa-allowed-claims-2026.md`)

## Process étape par étape

### Étape 1 — Création du compte TéléIcare

1. Aller sur https://teleicare.dgccrf.bercy.gouv.fr/
2. Créer un compte "déclarant" (1 compte = 1 entreprise)
3. Renseigner :
   - SIRET (ou n° équivalent pour entité étrangère + représentant UE)
   - Adresse postale du représentant UE
   - Coordonnées du responsable conformité

### Étape 2 — Préparer le dossier (1 dossier = 1 SKU)

Pour chaque SKU MIDI. (Calme, Nuit, Humeur, Beauté, Énergie) :

**Composition** (à uploader en PDF) :
- Liste qualitative et quantitative complète
- Identification précise (nom latin pour plantes, forme chimique pour minéraux)
- Origine et fournisseur (façonnier)
- Posologie journalière maximale recommandée

**Étiquetage** (PDF du visuel final + texte) :
- Dénomination "Complément alimentaire"
- Allégations utilisées (avec référence EFSA)
- Toutes mentions obligatoires
- Avertissements spécifiques selon ingrédients
- Public à éviter (grossesse, allaitement, < 18 ans, traitement médical)

**Analyses qualité** (facultatif mais recommandé) :
- Bulletin HPLC du façonnier
- Analyse microbiologique
- Recherche métaux lourds (plomb, cadmium, mercure)

### Étape 3 — Soumission

1. Login TéléIcare
2. "Nouvelle déclaration" > "Complément alimentaire"
3. Remplir formulaire en ligne (≈ 30 min/SKU)
4. Uploader les PDFs (composition + étiquetage)
5. Valider

### Étape 4 — Suivi

- Accusé de réception immédiat
- Délai DGCCRF : **2 mois**
- 3 issues possibles :
  - ✅ **Pas de réponse à 2 mois** → autorisé tacitement
  - ✅ **Validation explicite** (rare)
  - 🚨 **Refus / demande complément** → corriger et re-soumettre

### Étape 5 — Vie du produit

Toute modification (changement formulation, étiquetage, claim) nécessite
une **nouvelle déclaration**.

## Pièges fréquents

- ❌ Soumettre sans représentant UE (refus garanti pour LLC US)
- ❌ Utiliser allégation hors EFSA (refus garanti)
- ❌ Mentionner usage thérapeutique (refus + amende potentielle)
- ❌ Oublier les mentions obligatoires
- ❌ Confondre DJR (dose journalière recommandée) et limite légale
- ❌ Mélatonine > 1 mg (reclassification médicament automatique)

## Nutrivigilance ANSES (post-mise sur marché)

Obligation **continue** une fois le produit en vente :
- Déclarer tout effet indésirable signalé par un client
- Système : https://www.anses.fr/fr/content/le-dispositif-de-nutrivigilance
- Gratuit
- Réactivité attendue : < 30 jours

Le SAV MIDI. doit avoir un protocole d'escalade Nutrivigilance pour tout
incident santé déclaré par client (réaction allergique, troubles digestifs, etc.).

## Ressources externes

- Synadiet (syndicat compléments) : https://www.synadiet.org/
- AxeRegel (cabinet réglementaire) : audit pré-lancement payant (~500-1000€)
- Avocats spécialisés droit alimentaire : audit allégations (~300€)
