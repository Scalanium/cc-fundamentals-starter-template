# Allégations EFSA autorisées — Compléments alimentaires FR/UE

> Mise à jour : 2026-01
> Source : Règlement (UE) n°432/2012 + ajouts annexes 2014-2025
> Référence agent : `regulatory-auditor`, `product-formulator`
> Voir aussi : `.claude/hooks/compliance/efsa-allowed-claims.yaml`

---

## Principe

Une allégation santé n'est utilisable que si :
1. Elle figure dans le règlement (UE) n°432/2012 ou ses ajouts
2. Le produit contient une **quantité significative** de l'ingrédient (≥ 15 % VNR pour vitamines/minéraux)
3. Le wording utilisé est **identique ou équivalent** au libellé autorisé
4. Aucune affirmation thérapeutique implicite n'est ajoutée

---

## Vitamines

### Vitamine B6

- "La vitamine B6 contribue à la régulation de l'activité hormonale"
- "La vitamine B6 contribue à un métabolisme énergétique normal"
- "La vitamine B6 contribue à des fonctions psychologiques normales"
- "La vitamine B6 contribue à réduire la fatigue"
- "La vitamine B6 contribue au métabolisme normal des protéines et du glycogène"

VNR : 1,4 mg/jour

### Vitamine B9 (folate)

- "Le folate contribue à des fonctions psychologiques normales"
- "Le folate contribue au métabolisme normal de l'homocystéine"
- "Le folate contribue à la croissance des tissus maternels durant la grossesse"

VNR : 200 µg/jour

### Vitamine B12

- "La vitamine B12 contribue à un métabolisme énergétique normal"
- "La vitamine B12 contribue à réduire la fatigue"
- "La vitamine B12 contribue à des fonctions psychologiques normales"

VNR : 2,5 µg/jour

### Vitamine C

- "La vitamine C contribue à la formation normale de collagène pour assurer la fonction normale des vaisseaux sanguins"
- "La vitamine C contribue à la formation normale de collagène pour assurer la fonction normale de la peau"
- "La vitamine C contribue à réduire la fatigue"
- "La vitamine C contribue au fonctionnement normal du système immunitaire"

VNR : 80 mg/jour

### Vitamine D

- "La vitamine D contribue à une fonction musculaire normale"
- "La vitamine D contribue au fonctionnement normal du système immunitaire"
- "La vitamine D contribue à des os normaux"
- "La vitamine D contribue à l'absorption normale du calcium et du phosphore"

VNR : 5 µg/jour (200 UI)

### Vitamine E

- "La vitamine E contribue à protéger les cellules contre le stress oxydatif"

VNR : 12 mg/jour

---

## Minéraux

### Magnésium

- "Le magnésium contribue à un métabolisme énergétique normal"
- "Le magnésium contribue à des fonctions psychologiques normales"
- "Le magnésium contribue à un fonctionnement normal du système nerveux"
- "Le magnésium contribue à une fonction musculaire normale"
- "Le magnésium contribue à réduire la fatigue"

VNR : 375 mg/jour

### Fer

- "Le fer contribue à réduire la fatigue"
- "Le fer contribue à un métabolisme énergétique normal"
- "Le fer contribue à un transport normal de l'oxygène dans l'organisme"
- "Le fer contribue au fonctionnement normal du système immunitaire"

VNR : 14 mg/jour

### Zinc

- "Le zinc contribue au maintien de cheveux normaux"
- "Le zinc contribue au maintien d'une peau normale"
- "Le zinc contribue au maintien d'ongles normaux"
- "Le zinc contribue à des fonctions cognitives normales"

VNR : 10 mg/jour

### Calcium

- "Le calcium est nécessaire au maintien d'une ossature normale"
- "Le calcium contribue à un métabolisme énergétique normal"
- "Le calcium contribue à une fonction musculaire normale"

VNR : 800 mg/jour

---

## Nutriments spécifiques

### Mélatonine — LIMITE LÉGALE 1 mg/dose journalière

- "La mélatonine contribue à réduire le temps d'endormissement" (dose ≥ 1 mg)
- "La mélatonine contribue à atténuer les effets du décalage horaire" (dose ≥ 0,5 mg)

⚠️ **JAMAIS dépasser 1 mg/jour** sinon reclassification médicament.
⚠️ JAMAIS utiliser "haute dose", "extra fort", "dose maximale".

### Biotine

- "La biotine contribue au maintien de cheveux normaux"
- "La biotine contribue au maintien d'une peau normale"
- "La biotine contribue à un métabolisme énergétique normal"

VNR : 50 µg/jour

### Acide hyaluronique

❌ Aucune allégation EFSA autorisée à ce jour.
✅ Mention possible : "Présence d'acide hyaluronique" (factuelle, sans claim).

### Collagène marin

❌ Aucune allégation directe sur les "rides" ou "anti-âge".
✅ Possible : claim indirect via vitamine C ("contribue à la formation normale de collagène").

---

## Plantes — Allégations en attente d'évaluation EFSA

Pour les plantes (sauge, houblon, mélisse, valériane, passiflore, safran, rhodiola,
maca, ginseng), les allégations EFSA sont **en attente d'évaluation** (statut "on hold").

**Pratique acceptée** (en attendant) :
- Mention de l'**usage traditionnel** : "Plante utilisée traditionnellement pour..."
- Renvoi à des sources reconnues : monographies HMPC (EMA), OMS, ESCOP
- Wording factuel sur la **composition** sans implication d'effet

### Wording sécurisé pour plantes courantes

- **Sauge officinale** : "Plante mellifère, traditionnellement utilisée en infusion."
- **Houblon** : "Plante de la famille des Cannabaceae, utilisée traditionnellement."
- **Mélisse** : "Plante aromatique des Lamiaceae."
- **Valériane** : "Racine traditionnellement utilisée dans les périodes de tension."
- **Safran (Crocus sativus)** : "Pistil utilisé en alimentation. Extrait standardisé en safranal."
- **Maca** : "Racine cultivée traditionnellement dans les Andes péruviennes."

⚠️ NE JAMAIS dire : "soulage", "traite", "atténue les symptômes", "réduit",
"calme" (au sens médical), "apaise" (au sens médical).

---

## Anti-patterns absolus (bloqués par hook)

| Wording interdit | Pourquoi | Wording conforme |
|---|---|---|
| "Soulage les bouffées de chaleur" | Allégation médicale | "Formule pensée pour la périménopause" |
| "Traite la ménopause" | Re-classification médicament | "Conçue pour accompagner la ménopause" |
| "Anti-rides" | DGCCRF 2024 — interdiction renforcée | "Pour la peau qui change" |
| "Anti-âge" | DGCCRF | "Pour les peaux matures" |
| "Réduit les symptômes" | Allégation médicale | "Routine quotidienne du milieu de vie" |
| "Guérit l'insomnie" | Médical | "Rituel du soir, pour bien dormir" |
| "Combat la dépression" | Médical | "Soutien des fonctions psychologiques" |
| "Haute dose mélatonine" | Reclassification | "Mélatonine 1 mg conforme" |
| "Black cohosh" | Avis ANSES hépatotoxicité | (à éviter en V1) |

---

## Mentions obligatoires sur chaque pack

Norme INCO 1169/2011 + réglementation française compléments :

1. **Dénomination** : "Complément alimentaire" (exact)
2. **Liste ingrédients** : ordre décroissant
3. **Quantité des ingrédients caractéristiques** : mg/u, % VNR
4. **Mode d'emploi** + posologie quotidienne
5. **Avertissements obligatoires** :
   - "Ne se substitue pas à une alimentation variée et équilibrée et à un mode de vie sain"
   - "Tenir hors de portée des enfants"
   - "Ne pas dépasser la dose journalière recommandée"
6. **Public à éviter** : enfants / grossesse / allaitement / traitement médical (selon ingrédients)
7. **DDM** (date de durabilité minimale)
8. **Numéro de lot**
9. **Coordonnées** du fabricant ou distributeur EU
