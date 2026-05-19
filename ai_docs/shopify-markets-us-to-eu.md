# Shopify — Configuration Markets US → EU pour MIDI.

> Référence pour `shopify-builder` et la skill `midi-shopify-stack`.

## Setup principal

- **Pays de la boutique** : États-Unis (entité Zanetti Advisory LLC)
- **Markets actif** : "France & Europe" (FR, BE, LU, CH, UE)
- **Devise principale** : EUR
- **Devise base boutique** : USD (mais ne s'affiche jamais — Markets prend le relais)

## Étape 1 — Création de la boutique

1. Plan : Shopify Basic ($29/mois) en V1, upgrade à Shopify ($79/mois) après Gate 1
2. Domain : `midi.fr` principal + `midi.com` redirect (à acheter J0)
3. Pays : United States
4. Adresse business : adresse de la LLC (Wyoming/Delaware)

## Étape 2 — Shopify Markets

### Configuration

1. Settings > Markets > Add market
2. Nom : "France & Europe"
3. Pays : FR (principal) + BE, LU, CH, IT, ES, DE, NL (extension future)
4. Currency : EUR (auto-convert depuis USD)
5. Language : Français
6. Domain : `midi.fr` (custom domain pour ce market)

### Pricing par market

- Price adjustment : "Manual" (on définit les prix EUR directement)
- Inclure taxes dans les prix affichés (norme EU)
- Round prices : à .90 (cohérent avec la grille 22.90/24.90/29.90)

## Étape 3 — Taxes (IOSS pour < 150€)

### Pour MIDI. (vente B2C cross-border)

1. **TVA française** : applicable dès le 1er euro de vente FR
2. **IOSS** (Import One-Stop Shop) :
   - Permet de collecter la TVA à l'achat (pas de frais douaniers surprise client)
   - Inscription via intermédiaire IOSS (E-CrossStu GmbH peut le faire)
   - Numéro IOSS à entrer dans Shopify > Taxes & duties
3. Settings > Taxes & duties > Collect duties at checkout : **ON** (pour EU)

### Logistique drop-ship Chine

Si tu utilises drop-shipping Chine → France (mémoire LUMZN suggère expéditeur DDP) :
- Demander au fournisseur de fournir le numéro IOSS
- OU souscrire IOSS via intermédiaire UE
- DDP (Delivered Duty Paid) : TVA et droits inclus, **0 € frais douane client**

## Étape 4 — Shopify Payments

⚠️ **Important** : Shopify Payments est dispo pour entités US sans problème, MAIS
le statement bancaire client français affichera "Stripe" ou "MIDI." selon config.

1. Settings > Payments > Activate Shopify Payments
2. Statement descriptor : `MIDI` (max 22 chars, apparait sur relevé carte client)
3. Customer billing statement : `MIDI. - Paris` (rassurant pour client FR)

### Méthodes de paiement à activer

- ✅ Carte (CB, Visa, MasterCard, Amex) — via Shopify Payments
- ✅ Apple Pay / Google Pay — auto activés
- ✅ PayPal — séparé, activer Settings > Payments > Additional payment methods
- ⚠️ Klarna / Alma (paiement 3-4×) — activer après Gate 1 si AOV > 60€

## Étape 5 — Shipping zones

Settings > Shipping and delivery > Manage rates

### France (pays principal)

- Standard 4,90€ (Colissimo 48h)
- Free shipping > 49€ (pousse l'AOV duo/trio)
- Express 9,90€ (Chronopost 24h)

### Belgique / Luxembourg / Suisse (Markets EU)

- Standard 9,90€
- Free shipping > 79€

### Reste UE (extension An 2)

- Standard 11,90€
- Free shipping > 89€

## Étape 6 — Shopify Subscriptions (natif)

Pas besoin de Recharge en V1, le natif suffit.

1. Apps > Shopify Subscriptions (gratuit)
2. Créer 4 plans :
   - **SOLO** : 1 produit/mois, prix de base
   - **DUO** : 2 produits/mois, -10 %
   - **TRIO** : 3 produits/mois, -15 %
   - **QUATUOR ★** : 4+ produits/mois, -20 %
3. Cancellation policy : "Anytime" (pas de minimum d'engagement)
4. Pause feature : ON
5. Skip next order : ON

## Étape 7 — Apps essentielles V1

| App | Coût | Pourquoi |
|---|---|---|
| Klaviyo | Free < 250 contacts | Email Welcome + Quiz follow-up |
| Loox Reviews | $9.99/mois Beginner | Avis avec photos (UGC) |
| Pandectes GDPR | Free | Bannière cookies RGPD obligatoire |
| Shopify Subscriptions | Free | Subscription native |
| Tally Forms (embed) | Free | Quiz du milieu de vie |

## Étape 8 — Domaines

1. Acheter `midi.fr` (~12€/an chez OVH ou Gandi)
2. Acheter `midi.com` (~15€/an chez Namecheap ou Cloudflare)
3. Settings > Domains > Connect existing
4. Configurer `midi.fr` comme primary domain pour le market "France & Europe"
5. Redirect `midi.com` → `midi.fr` (auto-redirect natif Shopify)

## Étape 9 — Mentions légales obligatoires FR

Toutes ces pages doivent exister :

- **CGV** (Conditions Générales de Vente) — obligation B2C
- **Mentions légales** — éditeur, hébergeur, SIREN/LLC ID
- **Politique de confidentialité** — RGPD
- **Politique cookies** — détaillée
- **Politique de retour** — 14 jours minimum (droit rétractation)
- **Garantie satisfait ou remboursé** — argument commercial (optionnel mais conseillé)
- **Page contact** — email + formulaire

Toutes accessibles depuis le footer.

## Étape 10 — Analytics & tracking

- Google Analytics 4
- Meta Pixel (Facebook + Instagram) — pour retargeting et lookalike
- TikTok Pixel — pour TikTok Ads après Gate 1
- Klaviyo (auto-installé)

Settings > Customer events > Add custom pixel pour chacun.

## Pièges fréquents

- ❌ Oublier IOSS → frais douane surprise client → churn 30 %+
- ❌ Vendre en USD au lieu d'EUR (Markets pas activé correctement)
- ❌ Statement Stripe au lieu de MIDI (panic client → chargeback)
- ❌ Pas de FR sur le checkout (UX cassée pour 80 % du trafic)
- ❌ CGV manquantes → DGCCRF peut bloquer la vente
- ❌ Politique retour < 14 jours → illégal en France
