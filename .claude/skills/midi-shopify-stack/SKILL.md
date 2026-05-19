---
name: midi-shopify-stack
description: Référentiel stack Shopify MIDI. — Markets US→EU, Subscriptions, Klaviyo, Loox, Pandectes. Génère sections Liquid prêtes à coller, flows Klaviyo, et configurations Markets. Use quand l'utilisateur travaille sur le thème Shopify.
context: fork
allowed-tools:
  - Read
  - Write
  - Edit
  - Grep
  - Glob
argument-hint: "section [name] | flow [klaviyo-name] | settings [feature] | apps"
---

# MIDI. — Skill Shopify Stack

## Step 1 : Charger les références (TOUJOURS)

```
Read ai_docs/shopify-markets-us-to-eu.md
Read ai_docs/brand-voice-midi.md
Glob app/shopify-theme/**/*.liquid (pour comprendre l'état actuel)
```

## Step 2 : Router selon l'argument

| Input | Mode |
|---|---|
| `section [name]` | Génère une section Liquid prête à coller |
| `flow [klaviyo-name]` | Génère le JSON d'un flow Klaviyo |
| `settings [feature]` | Documente la config Shopify Markets US→EU |
| `apps` | Liste des apps à installer V1 + ordre |
| empty | Menu |

## MODE 1 : section [name]

Sections supportées (par ordre de priorité V1) :

1. `hero-manifesto` — homepage hero avec manifeste
2. `quiz-milieu-vie` — 5 questions + capture email
3. `fiche-produit-sub` — fiche SKU avec toggle one-shot/abonnement
4. `coffret-fondation` — édition №1-100 numérotée + scarcity
5. `testimonials-loox` — récup avis Loox au format MIDI
6. `faq-meno` — 10 questions ménopause
7. `founder-story` — page À propos
8. `notre-science` — allégations EFSA + transparence

### Format de génération d'une section

Toujours fournir :
1. Le fichier `.liquid` complet (avec schema en bas)
2. Le CSS associé en `assets/<section>.css` (Tailwind-friendly)
3. Le JSON template `templates/<page>.json` (ajout de la section)
4. Une note sur l'audit `brand-voice-guardian` à lancer après

### Conventions strictes

- Shopify 2.0 (Section Groups + JSON templates uniquement)
- Liquid + Tailwind via PostCSS (pas de framework JS lourd)
- Schema settings i18n (FR + EN possible pour extension)
- Accessibilité AA minimum (contraste, alt, aria-labels)
- Mobile-first

## MODE 2 : flow [klaviyo-name]

Flows supportés :

- `welcome-quiz` : capture quiz → 3 emails J0/J3/J7
- `post-coffret-d7` : après achat coffret → onboarding subscription
- `abandoned-cart-meno` : panier abandonné, ton MIDI éditorial
- `subscription-thanks` : confirmation subscription + setup expectations
- `sub-cancel-save` : tentative de rétention avant cancel
- `birthday-midlife` : email anniversaire (40e, 45e, 50e, 55e, 60e)

### Format de génération

```json
{
  "flow_name": "welcome-quiz",
  "trigger": "Klaviyo Form 'quiz-midi-completed' submitted",
  "filters": ["consented to marketing", "not already customer"],
  "emails": [
    {
      "step": "J+0 immédiat",
      "subject": "...",
      "preview_text": "...",
      "body_markdown": "..."
    }
  ]
}
```

## MODE 3 : settings [feature]

Features supportées :

- `shopify-payments` — config US LLC + statement FR
- `taxes-iossfr` — IOSS + TVA + DDP
- `currencies-eur` — Markets EUR + rounding
- `language-fr` — checkout français
- `shipping-zones-eu` — France + UE
- `shopify-subscriptions` — 4 plans SOLO/DUO/TRIO/QUATUOR
- `domains` — midi.fr primary + midi.com redirect

## MODE 4 : apps

Liste prioritaire V1 :

| Ordre | App | Coût | Quand activer |
|---|---|---|---|
| 1 | Klaviyo | Free <250 | J+0 setup |
| 2 | Shopify Subscriptions | Free | J+0 setup |
| 3 | Pandectes GDPR | Free | J+1 (banner légal) |
| 4 | Loox Reviews | $9.99/mo | J+30 (1ers avis) |
| 5 | Tally Forms | Free | J+1 (quiz) |
| 6 | Search & Discovery (natif) | Free | J+0 |
| 7 | Shopify Inbox | Free | J+10 (chat) |

Ne PAS installer en V1 :
- PageFly / Shogun (page builders polluent le code)
- Recharge (le natif suffit jusqu'à Gate 2)
- Bold Upsell (tester le natif Shopify d'abord)
- Apps "magic AI" sketchy (DGCCRF watch sur claims)
