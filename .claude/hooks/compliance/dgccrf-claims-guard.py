#!/usr/bin/env python3
"""
DGCCRF Claims Guard — Hook PreToolUse pour Write/Edit
Bloque l'écriture de contenu contenant des allégations santé interdites
sur tout fichier dans app/, specs/, docs/ ou ai_docs/.

Note : les fichiers de référence (ai_docs/efsa-allowed-claims-2026.md,
ai_docs/synadiet-checklist.md) sont autorisés à contenir les mots
interdits car ils LISTENT les choses à éviter (whitelist).
"""
import json
import sys
import re
from pathlib import Path

# Whitelist : fichiers qui PEUVENT contenir les mots interdits (ils les documentent)
WHITELIST_FILES = {
    "efsa-allowed-claims-2026.md",
    "synadiet-checklist.md",
    "brand-voice-midi.md",
    "concurrence-femtech-fr.md",
    "dgccrf-claims-guard.py",
    "efsa-allowed-claims.yaml",
    "PLAN-FEMTECH-MENOPAUSE-A-Z.md",
    "MIDI-ARCHITECTURE.md",
    "MIDI-INSTALL.md",
}

# Whitelist : skills et agents qui documentent les règles
WHITELIST_DIRS = {
    ".claude/skills/midi-formulation",
    ".claude/skills/midi-tiktok-scripts",
    ".claude/skills/midi-shopify-stack",
    ".claude/agents",
    ".claude/hooks/compliance",
}

# Patterns interdits (lower-case, regex)
FORBIDDEN = [
    # Lexique anti- (claims interdits DGCCRF 2024)
    (r"\banti[- ]?âge\b", "lexique anti- interdit"),
    (r"\banti[- ]?rides?\b", "lexique anti- interdit"),
    (r"\banti[- ]?ménopause\b", "lexique anti- interdit"),
    (r"\banti[- ]?vieillissement\b", "lexique anti- interdit"),
    # Allégations médicales (reclassification médicament)
    (r"\bsoulage(?:r|s)? les bouffées\b", "allégation médicale"),
    (r"\btraite(?:r|s)? la ménopause\b", "allégation médicale"),
    (r"\bguérir? l'insomnie\b", "allégation médicale"),
    (r"\bcombat(?:re|s|tre)? la dépression\b", "allégation médicale"),
    (r"\bréduit les symptômes\b", "allégation médicale"),
    # Termes commerciaux risqués
    (r"\bhaute dose\b", "terme à risque (mélatonine notamment)"),
    (r"\bextra fort\b", "terme à risque"),
    (r"\bdose maximale\b", "terme à risque"),
    # Ingrédients interdits
    (r"\bblack cohosh\b", "ingrédient déconseillé (hépatotoxicité ANSES)"),
    (r"\bcimicifuga racemosa\b", "ingrédient déconseillé (= black cohosh)"),
]


def is_whitelisted(file_path: str) -> bool:
    """Vérifie si le fichier est dans la whitelist (documentation des règles)."""
    if not file_path:
        return False
    name = Path(file_path).name
    if name in WHITELIST_FILES:
        return True
    # Normalise le path en POSIX pour matching cross-platform
    normalized = file_path.replace("\\", "/")
    for d in WHITELIST_DIRS:
        if d in normalized:
            return True
    return False


def is_production_path(file_path: str) -> bool:
    """Vérifie que le fichier sera distribué au client final."""
    if not file_path:
        return False
    normalized = file_path.replace("\\", "/")
    return any(
        prefix in normalized
        for prefix in ["app/", "specs/", "docs/", "ai_docs/"]
    )


def main():
    try:
        payload = json.loads(sys.stdin.read())
    except (json.JSONDecodeError, ValueError):
        # Pas de payload valide = passage transparent
        sys.exit(0)

    tool = payload.get("tool_name", "")
    if tool not in ("Write", "Edit"):
        sys.exit(0)

    tool_input = payload.get("tool_input", {})
    file_path = tool_input.get("file_path", "")

    # Whitelist : on autorise les fichiers de référence à mentionner les termes
    if is_whitelisted(file_path):
        sys.exit(0)

    # Hors paths production : on ne s'en mêle pas
    if not is_production_path(file_path):
        sys.exit(0)

    content = (
        tool_input.get("content", "")
        or tool_input.get("new_string", "")
    )

    violations = []
    for pattern, label in FORBIDDEN:
        match = re.search(pattern, content, re.IGNORECASE)
        if match:
            violations.append((match.group(0), label))

    if violations:
        print(
            f"\n❌ DGCCRF CLAIMS GUARD — écriture bloquée dans {file_path}",
            file=sys.stderr,
        )
        print("Allégations interdites détectées :", file=sys.stderr)
        for match_text, label in violations:
            print(f"  • '{match_text}' — {label}", file=sys.stderr)
        print(
            "\n→ Reformule via @regulatory-auditor avant retry.",
            file=sys.stderr,
        )
        print(
            "→ Voir ai_docs/efsa-allowed-claims-2026.md pour les wordings autorisés.",
            file=sys.stderr,
        )
        sys.exit(2)  # exit 2 = block

    sys.exit(0)


if __name__ == "__main__":
    main()
