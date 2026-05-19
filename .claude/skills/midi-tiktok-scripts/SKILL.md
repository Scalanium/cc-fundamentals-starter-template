---
name: midi-tiktok-scripts
description: Génère scripts TikTok 15-60s pour la marque MIDI. (ménopause), ton éditorial founder-led. Respect strict mots interdits + hooks 3s testés. Use quand l'utilisateur veut planifier ou produire du contenu vidéo court.
context: fork
allowed-tools:
  - Read
argument-hint: "[angle] | [duration]s | hook-test [angle] | 10-pack [theme]"
---

# MIDI. — Skill TikTok Scripts

## Step 1 : Charger les références (TOUJOURS)

```
Read ai_docs/brand-voice-midi.md
Read specs/PLAN-FEMTECH-MENOPAUSE-A-Z.md (§ "Phase 1 — Acquisition organique")
```

Sans ces fichiers, refuse de générer.

## Step 2 : Règles voix MIDI (à respecter ABSOLUMENT)

```
✅ FOUNDER DIRECT ADDRESS
   - "je", "moi", "mes 44 ans"
   - Tutoiement direct vers l'audience ("tu")
   - Storytelling personnel, pas marketing

✅ STRUCTURE EN 5 BEATS (peu importe la durée)
   - Hook 0-3s (la première phrase doit choquer/intriguer)
   - Tension (le problème non résolu)
   - Pivot (l'angle MIDI., la solution proposée)
   - Payoff (la preuve, la promesse vérifiable)
   - CTA en bio (jamais en voix-off, toujours en sticker visuel)

❌ INTERDIT (hook compliance bloque)
   - "soulage", "traite", "guérit", "anti-âge", "anti-rides"
   - Promesses chiffrées non sourçables ("-50% des bouffées en 2 semaines")
   - "haute dose", "extra fort"
   - Comparaisons négatives explicites avec concurrent ("Ymea c'est nul")

❌ ÉVITER (mauvais brand)
   - Émojis (sauf 1 emoji discret en sticker hook)
   - Points d'exclamation (max 1 par script)
   - Mots "miracle", "révolutionnaire", "incroyable"
   - "Vous" / formel
```

## Step 3 : Router selon l'argument

| Input | Mode |
|---|---|
| `[angle]` (ex: "intro founder", "anti-pharma") | 1 script |
| `[duration]s` (15s, 30s, 45s, 60s) | Force la durée |
| `hook-test [angle]` | 5 hooks différents pour A/B test |
| `10-pack [theme]` | Pack de 10 scripts cohérents |
| empty | Menu |

## MODE 1 : script unique

Format de sortie :

```
══════════════════════════════════════════
  TIKTOK SCRIPT — MIDI.
══════════════════════════════════════════

ANGLE        : intro founder reveal
DURÉE        : 45s
FORMAT       : voix-face caméra + B-roll plantes
HOOK SCORE   : 8/10 (curiosité + relatable)

────── SCRIPT ──────

[0-3s] HOOK
"À 44 ans, j'ai créé une marque qu'on m'a dit de ne pas créer."

[3-10s] TENSION
"Pourquoi ? Parce que personne ne veut parler de ménopause.
Ni les marques. Ni les médias. Ni nos mères."

[10-25s] PIVOT
"Mais en pharmacie, les options datent de 1995.
Et en santé, on me parle hormones. Point.
Moi je voulais autre chose. Des plantes. Du soin. De la modernité."

[25-40s] PAYOFF
"Alors j'ai sourcé. Lu 200 études EFSA. Trouvé un façonnier en Béarn.
5 formulations. Aucune hormone. Tout transparent.
Ça s'appelle MIDI."

[40-45s] CTA STICKER
"Lien en bio. 100 coffrets numérotés. Lancement dans 21 jours."

────── INSTRUCTIONS TOURNAGE ──────

CADRE        : portrait, lumière naturelle, plan poitrine
DÉBIT        : tranquille, pas pressé
INTONATION   : sûre mais douce (pas survendeur)
B-ROLL       : 3-5 plans plantes/poudres/flacons (4s chacun)
MUSIQUE      : trend du moment OU silence + texte typo
TEXTE ÉCRAN  : reprends les phrases clés en surimpression

────── COMPLIANCE ──────

✓ Aucun claim médical
✓ Aucun mot interdit lexique
✓ Pas de promesse chiffrée
✓ EFSA-safe (aucune allégation produit)

────── A/B TEST ──────

Variation à tester :
- Hook alternatif : "Ma mère m'a dit de ne pas en parler. Voilà pourquoi je le fais quand même."
- Durée alt : 60s avec plus de tension act
```

## MODE 2 : hook-test [angle]

Génère **5 hooks différents** pour le même angle, à publier en A/B test :

```
ANGLE : intro founder

HOOK #1 (curiosité)
"À 44 ans, j'ai créé une marque qu'on m'a dit de ne pas créer."

HOOK #2 (provoc)
"En pharmacie, la solution ménopause date de 1995."

HOOK #3 (relatable)
"J'ai mes premières bouffées de chaleur depuis 8 mois.
Et j'en ai marre qu'on me dise que c'est normal."

HOOK #4 (statement)
"La moitié de ta vie commence à 45 ans.
Personne ne te le dit. Moi si."

HOOK #5 (question-piège)
"Pourquoi aux US le marché ménopause vaut 600 milliards
et en France il vaut zéro ?"

→ Recommandation : tourner tous les 5 le même jour,
  publier 1/jour pendant 5 jours, garder le top-2 en CAC.
```

## MODE 3 : 10-pack [theme]

Génère 10 scripts cohérents sur un thème (voir PLAN §"Phase 1 — 10 premières vidéos") :

1. Intro founder reveal
2. Anti-pharma (montre alternatives moches)
3. Éducation chauffée (5 choses ignorées sur périménopause)
4. POV (réveil 3h du matin pour la 4e nuit)
5. Manifesto (lecture du manifeste)
6. Concurrent reveal (US 600 Mds vs FR 0)
7. Ingrédients macro (5 plantes choisies)
8. Témoignages seed (3 testeuses)
9. Édition fondation scarcity (100 numérotés)
10. CTA simple (-20% waitlist)

Pour chaque vidéo : hook + 3 beats + CTA + B-roll instructions.

## Step finale : auto-lancer brand-voice-guardian + regulatory-auditor

Après chaque script généré, RAPPELE à l'utilisateur de lancer :
- `@brand-voice-guardian` sur le texte (score sur 10)
- `@regulatory-auditor` sur le texte (audit compliance JSON)

Sans ces deux audits, le script ne doit PAS être publié.
