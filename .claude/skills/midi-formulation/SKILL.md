---
name: midi-formulation
description: Guide formulation 5 SKU MIDI. EFSA-compliant. Vérifie composition contre plantes autorisées (Arrêté 24 juin 2014) et allégations validées EFSA. Use quand l'utilisateur demande de formuler, vérifier un ingrédient, lister des claims, ou préparer un dossier DGCCRF.
context: fork
allowed-tools:
  - Read
  - Grep
argument-hint: "[sku-name] | check [ingredient] | claims-for [vitamin] | label [sku]"
---

# MIDI. — Skill Formulation EFSA

## Step 1 : Charger les références (TOUJOURS avant tout conseil)

```
Read ai_docs/efsa-allowed-claims-2026.md
Read ai_docs/synadiet-checklist.md
Read specs/PLAN-FEMTECH-MENOPAUSE-A-Z.md (§ "Catalogue produits")
```

Sans ces fichiers, refuse de donner une formulation.

## Step 2 : Router selon l'argument

| Input | Mode |
|---|---|
| `calme` / `nuit` / `humeur` / `beaute` / `energie` | SKU detail |
| `check [ingredient]` | Ingredient verification |
| `claims-for [vitamine\|mineral\|plante]` | Claims listing |
| `label [sku]` | Étiquetage prêt à imprimer |
| empty | Menu |

## Step 3 : Règles strictes (ne jamais dévier)

```
❌ AUCUN ingrédient hors Arrêté du 24 juin 2014
❌ AUCUNE hormone (DHEA, prégnénolone)
❌ Black cohosh INTERDIT V1 (avis ANSES hépatotoxicité)
❌ Mélatonine > 1 mg/jour INTERDIT (reclassification médicament)
❌ AUCUN claim médical, anti-âge, ou allégation hors EFSA
✅ Toute plante hors EFSA : wording "usage traditionnel" uniquement
✅ Toute affirmation citée doit avoir sa source (ID EFSA ou règlement n°...)
```

## MODE 1 : SKU DETAIL

Pour un SKU donné, retourner JSON structuré :

```json
{
  "sku": "calme",
  "target": "bouffées de chaleur, sueurs nocturnes, irritabilité (périmenopause)",
  "formulation": {
    "ingredients": [
      {"name": "Sauge officinale", "latin": "Salvia officinalis",
       "qty_mg": 400, "form": "extrait sec 4:1", "source_arrete_2014": true},
      ...
    ],
    "format_pack": "gélule végétale 500mg",
    "posology": "2 gélules/jour avec un verre d'eau",
    "duration": "30 jours (60 gélules)",
    "warnings": ["Déconseillé en cas de grossesse, allaitement, < 18 ans"]
  },
  "claims_authorized": [
    {"claim": "La vitamine B6 contribue à la régulation de l'activité hormonale",
     "source": "Règlement (UE) n°432/2012 ID 4220"}
  ],
  "claims_forbidden_for_this_sku": [
    "soulage les bouffées de chaleur",
    "traite la ménopause"
  ],
  "cogs_breakdown_eur": {
    "raw_materials": 1.80,
    "facon_packaging": 1.50,
    "flacon_etiquette": 0.90,
    "carton_outer": 0.30,
    "total": 4.50
  },
  "pricing_suggested": {
    "subscription_monthly_eur": 24.90,
    "oneshot_eur": 29.90,
    "margin_brute_pct": 81
  },
  "compliance_status": "READY_FOR_DGCCRF | NEEDS_AUDIT | BLOCKED",
  "next_actions": ["soumettre TéléIcare", "demande devis Lustrel"]
}
```

## MODE 2 : check [ingredient]

Vérifier qu'un ingrédient est utilisable :

```json
{
  "ingredient": "extrait de safran",
  "authorized_complement_alimentaire_fr": true,
  "arrete_2014_listed": true,
  "claim_efsa_status": "on_hold (plante)",
  "max_dose_recommended": "30 mg/jour extrait Affron® (titré 8% safranal)",
  "wording_safe": "Pistil utilisé en alimentation. Extrait standardisé en safranal.",
  "wording_forbidden": ["soulage l'anxiété", "anti-dépresseur naturel"],
  "supplier_options": ["Pharmactive Biotech", "Lustrel Labs (intermédiaire)"]
}
```

## MODE 3 : claims-for [substance]

Retourner LISTE EXHAUSTIVE des claims EFSA pour cette substance, citant
la source exacte. Préciser la quantité minimum requise (≥ 15 % VNR pour
vitamines/minéraux) pour pouvoir utiliser le claim.

## MODE 4 : label [sku]

Générer l'étiquetage prêt à imprimer :

```
========== ÉTIQUETAGE MIDI. CALME ==========

[FACE]
MIDI.
CALME
Complément alimentaire

[DOS]
INGRÉDIENTS (par 2 gélules) :
- Sauge officinale (Salvia officinalis), extrait sec 4:1 ... 400 mg
- Houblon (Humulus lupulus), extrait sec ........................... 200 mg
- Mélisse (Melissa officinalis), poudre ............................. 150 mg
- Magnésium bisglycinate ............................................. 120 mg (32% VNR)
- Vitamine B6 (pyridoxal-5-phosphate) ............................... 1,4 mg (100% VNR)
- Gélule végétale (HPMC), antiagglomérant : silice

VALEURS NUTRITIONNELLES MOYENNES (par 2 gélules) :
- Magnésium ........ 120 mg (32% des Valeurs Nutritionnelles de Référence)
- Vitamine B6 ...... 1,4 mg (100% des VNR)

ALLÉGATIONS :
"La vitamine B6 contribue à la régulation de l'activité hormonale."
"Le magnésium contribue à des fonctions psychologiques normales."

MODE D'EMPLOI :
2 gélules par jour avec un grand verre d'eau, de préférence le matin.

AVERTISSEMENTS :
- Ne se substitue pas à une alimentation variée et équilibrée et à un mode de vie sain.
- Tenir hors de portée des enfants.
- Ne pas dépasser la dose journalière recommandée.
- Déconseillé pendant la grossesse, l'allaitement et chez les enfants < 18 ans.
- En cas de traitement médical, demander avis à un professionnel de santé.

CONSERVATION : à conserver à l'abri de la lumière et de la chaleur.

DDM : voir au-dessous          LOT : voir au-dessous

Fabriqué en France pour MIDI.
Représentant UE : [Nom + adresse représentant UE]
www.midi.fr
```
