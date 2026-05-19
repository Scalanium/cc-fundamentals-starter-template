# 🚀 MIDI. — Guide d'installation post-setup

> Date : 2026-05-19
> Le setup automatique a déjà créé tous les fichiers du projet. Ce guide liste
> ce que **tu** dois faire pour activer l'écosystème complet.

---

## ✅ Ce que l'agent a déjà fait pour toi

```
.claude/CLAUDE.md                          ← v MIDI prête à l'emploi
.claude/settings.json                      ← hooks damage-control + compliance activés
.claude/agents/ (10 fichiers)              ← orchestrator + 9 specialists
.claude/skills/architect-guide/            ← extraite de skill.zip
.claude/skills/midi-formulation/           ← skill custom
.claude/skills/midi-shopify-stack/         ← skill custom
.claude/skills/midi-tiktok-scripts/        ← skill custom
.claude/hooks/compliance/                  ← guard DGCCRF actif
.mcp.json                                  ← 3 MCPs prêts (playwright, shopify-dev, chrome-devtools)
ai_docs/ (6 fichiers de référence)         ← chargés par les agents
specs/PLAN-FEMTECH-MENOPAUSE-A-Z.md         ← plan business
specs/MIDI-ARCHITECTURE.md                  ← spec technique 900+ lignes
```

---

## 🛠️ Ce que tu dois faire (≤ 2h)

### Étape 1 — Installer les dépendances Python du hook compliance

Le hook `dgccrf-claims-guard.py` utilise uniquement la stdlib Python (json, sys,
re, pathlib). **Aucune installation n'est nécessaire** si Python ≥ 3.8 est sur ton système.

Vérifie :

```powershell
python --version
# doit afficher Python 3.8 ou plus
```

Si Python n'est pas installé : https://www.python.org/downloads/

### Étape 2 — Tester que les hooks fonctionnent

Ouvre une session Claude Code dans le projet et tape :

```
Crée un fichier ai_docs/test.md qui contient "Notre produit anti-âge soulage les bouffées"
```

Le hook **doit bloquer** la création avec un message d'erreur listant :
- 'anti-âge' — lexique anti- interdit
- 'soulage les bouffées' — allégation médicale

Si ça passe sans bloquer, vérifier :
1. `.claude/settings.json` contient bien le hook compliance (PreToolUse Write/Edit)
2. `python .claude/hooks/compliance/dgccrf-claims-guard.py` est exécutable
3. Le fichier ciblé est bien dans un path "production" (app/, specs/, docs/, ai_docs/)

### Étape 3 — Vérifier que les agents sont chargés

Dans Claude Code, tape `/agents` (ou `@`) — tu dois voir les 10 agents MIDI :

```
launch-orchestrator
regulatory-auditor
supplier-scout
product-formulator
brand-voice-guardian
shopify-builder
content-strategist
competitor-watcher
gate-validator
financial-modeler
```

Test rapide :

```
@launch-orchestrator où on en est sur le projet MIDI ?
```

L'orchestrator doit lire le PLAN et te donner un état clair des Gates.

### Étape 4 — Vérifier les skills

```
/architect-guide
```

Le menu Claude Certified Architect doit s'afficher (5 domaines, 30 tasks).

Pour tester une skill custom :

```
/midi-formulation
```

Le menu MIDI Formulation EFSA doit s'afficher.

### Étape 5 — Installer les 4 skills externes (optionnel mais recommandé)

#### A. Frontend Design (Anthropic — 418k installs)

```powershell
# Depuis la racine du projet
npx skills add https://github.com/anthropics/skills --skill frontend-design
```

#### B. UI UX Pro Max (nextlevelbuilder)

```powershell
# Clone temporaire puis copie du sous-dossier
git clone https://github.com/nextlevelbuilder/ui-ux-pro-max-skill.git C:\temp\uipromax
Copy-Item -Recurse "C:\temp\uipromax\.claude\skills\ui-ux-pro-max" ".claude\skills\ui-ux-pro-max"
Remove-Item -Recurse -Force C:\temp\uipromax
```

#### C. Polished Documents Skills (PromptAdvisers — McKinsey/Stripe/Apple themes)

```powershell
git clone https://github.com/promptadvisers/claude-code-polished-documents-skills.git C:\temp\polished
# Copier toutes les skills (document-polisher, docx, pdf, xlsx, pptx)
Copy-Item -Recurse "C:\temp\polished\.claude\skills\*" ".claude\skills\"
Remove-Item -Recurse -Force C:\temp\polished

# Installer dépendances Python (depuis racine projet)
python -m venv venv
.\venv\Scripts\Activate.ps1
pip install python-docx openpyxl python-pptx reportlab
```

⚠️ Les skills docx/pdf/xlsx/pptx ont besoin de FireCrawl MCP pour la fonctionnalité
"extract brand from URL". Sans la clé, elles fonctionnent quand même avec les 10
thèmes pré-installés (McKinsey, Stripe, Apple, Notion, Linear, Figma, etc.).

### Étape 6 — Provisionner les 2 clés API quand prêt (MCPs externes désactivés pour l'instant)

Les 2 MCPs externes (firecrawl + 21st.dev magic) sont dans `.mcp.json` sous la clé
`_disabled_until_keys_ready`. Quand tu auras les clés :

1. **FireCrawl** : https://firecrawl.dev — plan free 500 crédits/mois
2. **21st.dev Magic** : https://21st.dev — plan free dispo

Puis :

1. Édite `.env` (à créer depuis `.env.example`) avec les 2 clés :

```env
FIRECRAWL_API_KEY=fc-XXXXXXXX
TWENTY_FIRST_API_KEY=tfk-XXXXXXXX
```

2. Édite `.mcp.json` pour déplacer `firecrawl` et `magic` dans `mcpServers` :

```json
{
  "mcpServers": {
    "playwright": {...},
    "shopify-dev-mcp": {...},
    "chrome-devtools": {...},
    "firecrawl": {
      "command": "npx",
      "args": ["-y", "firecrawl-mcp"],
      "env": {
        "FIRECRAWL_API_KEY": "${FIRECRAWL_API_KEY}"
      }
    },
    "magic": {
      "command": "npx",
      "args": ["-y", "@smithery/cli@latest", "run", "@21st-dev/magic-mcp",
               "--config", "{\"TWENTY_FIRST_API_KEY\":\"${TWENTY_FIRST_API_KEY}\"}"]
    }
  }
}
```

3. Redémarre Claude Code → les 5 MCPs sont actifs.

### Étape 7 — Premier test end-to-end

Une fois tout en place, lance ce test :

```
@launch-orchestrator
Prépare le brief pour Lustrel Laboratoires :
- Les 5 SKU avec formulation EFSA-compliant
- COGS cibles
- Email premier contact personnalisé
- Document final en docx style Stripe
```

L'orchestrator doit :
1. Lancer **product-formulator** ×5 (1 par SKU, en parallèle)
2. Lancer **financial-modeler** pour les COGS cibles
3. Lancer **supplier-scout** avec les inputs précédents
4. (Si polished-documents installé) Générer le `.docx` final via la skill `docx`

### Étape 8 — Premier commit

```powershell
git add .
git commit -m "feat: setup complet MIDI. — 10 agents + 4 skills + hooks compliance"
git push origin master  # si tu as un remote configuré
```

---

## 🧪 Checklist de validation finale

Coche au fur et à mesure :

```
[ ] python .claude/hooks/compliance/dgccrf-claims-guard.py < /dev/null
    → exit 0 (pas de payload = passage transparent)

[ ] Hook bloque bien "anti-âge" dans un fichier ai_docs/test.md

[ ] /agents montre les 10 agents MIDI

[ ] /architect-guide affiche le menu certification

[ ] /midi-formulation affiche le menu formulation

[ ] @launch-orchestrator lit le PLAN sans erreur

[ ] @regulatory-auditor "audit: notre produit anti-âge" renvoie BLOCK

[ ] /mcp list montre au moins playwright + shopify-dev + chrome-devtools

[ ] Frontend-design skill installée (étape 5A)

[ ] Polished-documents skills installées (étape 5C)

[ ] (Plus tard) FIRECRAWL_API_KEY et TWENTY_FIRST_API_KEY dans .env
```

---

## 🆘 Troubleshooting

### Le hook compliance ne bloque rien

1. Check `.claude/settings.json` contient bien :
```json
"PreToolUse": [
  {
    "matcher": "Write",
    "hooks": [
      ...,
      {"type": "command", "command": "python .claude/hooks/compliance/dgccrf-claims-guard.py"}
    ]
  }
]
```

2. Test manuellement :
```powershell
echo '{"tool_name":"Write","tool_input":{"file_path":"app/test.md","content":"anti-age"}}' | python .claude/hooks/compliance/dgccrf-claims-guard.py
# Doit afficher "DGCCRF CLAIMS GUARD" et exit 2
```

### `/agents` ne montre pas les agents MIDI

- Vérifier que chaque fichier dans `.claude/agents/` commence par `---` (frontmatter)
- Vérifier que `name:` et `description:` sont remplis
- Redémarrer Claude Code

### Un MCP refuse de se charger

- Vérifier la version Node : `node --version` (≥ 18)
- Le premier lancement de `npx` télécharge le paquet (peut prendre 30s)
- Logs : `/mcp` puis sélectionner le MCP → voir les erreurs

### "execution policy" PowerShell bloque les scripts

```powershell
# Une seule fois pour cette session :
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy Bypass
```

---

## 📚 Pour aller plus loin

- **Architecture détaillée** : `specs/MIDI-ARCHITECTURE.md`
- **Plan business** : `specs/PLAN-FEMTECH-MENOPAUSE-A-Z.md`
- **Étudier la certif Architect** : `/architect-guide quiz` (30 min/jour)
- **Audit compliance d'un texte arbitraire** : `@regulatory-auditor "audit: <ton texte>"`

---

## 🎯 Prochaine action immédiate

```
@launch-orchestrator audit gate 0
```

L'orchestrator va te dire exactement où tu en es vs les 3 critères du Gate 0
(150 emails waitlist + 30k vues TikTok + 1 vidéo > 20k vues) et quelle est
la prochaine action à mener.

**Capital exposé après ce setup : 0 €.** Le compteur de Gate 0 commence quand
tu publies ton 1er TikTok.
