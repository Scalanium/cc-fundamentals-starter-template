# MIDI. — DTC femtech ménopause/périménopause

Marque DTC française de compléments alimentaires sans hormones pour
femmes 45-65 ans en périménopause, ménopause, post-ménopause.
Positionnement éditorial premium — Stripes Beauty × Aesop.

## Stack

- **Boutique** : Shopify (pays US — Zanetti Advisory LLC, Markets EU EUR)
- **Thème** : custom Liquid dans `app/shopify-theme/`
- **Email** : Klaviyo (Welcome + Quiz)
- **Subscription** : Shopify Subscriptions natif
- **Façonnier** : Lustrel Laboratoires (FR) — fallbacks Vibraforce, Biofarma
- **Compliance** : DGCCRF TéléIcare + Nutrivigilance ANSES

## Règle d'or compliance (HOOK ACTIF)

**JAMAIS d'allégation médicale**. Seules les allégations EFSA listées
dans `.claude/hooks/compliance/efsa-allowed-claims.yaml` sont autorisées.

Mots INTERDITS dans tout contenu produit (site, fiches, scripts, emails) :
  • "soulage les bouffées" / "traite la ménopause" / "guérit"
  • "réduit les symptômes" / "anti-rides" / "anti-âge"
  • "haute dose" / mélatonine > 1mg/j / black cohosh

→ Le hook `dgccrf-claims-guard.py` bloque toute Write/Edit qui contient ces termes.

## Quick Reference

- Plan business           : `specs/PLAN-FEMTECH-MENOPAUSE-A-Z.md`
- Architecture setup      : `specs/MIDI-ARCHITECTURE.md`
- Guide d'installation    : `specs/MIDI-INSTALL.md`
- Plans actifs            : `specs/todo/`
- Plans terminés          : `specs/done/`
- Docs réglementaires     : `ai_docs/`
- Thème Shopify           : `app/shopify-theme/`

## Sous-agents disponibles (10)

`launch-orchestrator` (hub) · `regulatory-auditor` · `supplier-scout` ·
`product-formulator` · `brand-voice-guardian` · `shopify-builder` ·
`content-strategist` · `competitor-watcher` · `gate-validator` ·
`financial-modeler`

Délègue toujours via `launch-orchestrator` (hub-and-spoke).

## Commandes

- `/EA-plan <feature>`    : nouveau plan dans specs/todo/
- `/EA-build <plan>`      : implémenter
- `/EA-validate`          : tests + checks compliance
- `/architect-guide`      : coach certif Claude Architect

## Gates business

- Gate 0 (J+7)  : 150 emails + 30k vues TikTok
- Gate 1 (J+60) : 100 ventes coffret + 25% sub + CAC < 30€
- Gate 2 (J+90) : 200 abonnées + CAC < 50€ + rétention > 70%

## Notes

- Garder ce fichier sous 500 tokens
- Aucun secret en commit (`.env.local`, `settings.local.json` gitignored)
- Tout détail produit/SKU dans specs ou ai_docs, jamais ici
