#!/usr/bin/env python3
# SPDX-License-Identifier: AGPL-3.0-or-later
"""Vérifie les modules YAML proposés à azalplus-modules.

Emploi :
    python3 scripts/valider_modules.py modules/mon_module.yml [autres.yml ...]
    python3 scripts/valider_modules.py --tous      # tout le dépôt (rapport)

Bloquant (code de sortie 1) :
  - nom de fichier en snake_case, sous modules/ ou examples/ ;
  - YAML lisible, avec `nom` (texte) et `champs` (liste non vide) ;
  - chaque champ a un `nom` en snake_case et un `type` connu du schéma ;
  - aucun secret : clé d'API, jeton, mot de passe écrit en clair, clé privée,
    IBAN.

Avertissement seulement : la validation complète contre
schemas/module.schema.json (le schéma est en retard sur une partie des
modules existants ; il sera mis à jour).
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

import yaml

RACINE = Path(__file__).resolve().parents[1]
SCHEMA = RACINE / "schemas" / "module.schema.json"

NOM_FICHIER = re.compile(r"^(modules|examples)(/[a-z0-9_]+)*/[a-z0-9_]+\.ya?ml$")
NOM_CHAMP = re.compile(r"^[a-z][a-z0-9_]*$")

# Ce qui ne doit JAMAIS être publié. Les exemples volontaires du dépôt
# (« sk-ant-... » dans une aide) ne correspondent pas : il faut une vraie
# longueur de clé.
SECRETS = [
    ("clé Anthropic", re.compile(r"sk-ant-[A-Za-z0-9_\-]{20,}")),
    ("clé OpenAI ou Mistral", re.compile(r"\bsk-[A-Za-z0-9]{20,}")),
    ("clé AWS", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("jeton GitHub", re.compile(r"\bgh[pousr]_[A-Za-z0-9]{30,}")),
    ("clé Google", re.compile(r"\bAIza[0-9A-Za-z_\-]{30,}")),
    ("clé privée", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("IBAN", re.compile(r"\bFR\d{2}(?:\s?\d{4}){5}\s?\d{3}\b")),
    ("mot de passe en clair",
     re.compile(r"(?im)^\s*(?:password|mot_de_passe|secret|api_key|token)\s*:\s*['\"]?(?!\s*$)(?!null\b)(?!\"\")[^\s#'\"]{6,}")),
]


def _types_connus() -> set[str]:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    return set(schema["properties"]["champs"]["items"]["properties"]["type"]["enum"])


def verifier(chemin: Path, types: set[str], schema: dict | None) -> tuple[list[str], list[str]]:
    """Rend (erreurs, avertissements) pour un fichier."""
    erreurs: list[str] = []
    avertissements: list[str] = []
    relatif = chemin.resolve().relative_to(RACINE).as_posix()

    if not NOM_FICHIER.match(relatif):
        erreurs.append("nom de fichier : snake_case attendu, sous modules/ ou examples/")

    texte = chemin.read_text(encoding="utf-8")
    for libelle, motif in SECRETS:
        if motif.search(texte):
            erreurs.append(f"secret probable ({libelle}) : à retirer, jamais publié")

    try:
        donnees = yaml.safe_load(texte)
    except yaml.YAMLError as e:
        erreurs.append(f"YAML illisible : {str(e).splitlines()[0]}")
        return erreurs, avertissements

    if not isinstance(donnees, dict):
        erreurs.append("le module doit être un dictionnaire YAML")
        return erreurs, avertissements
    if not isinstance(donnees.get("nom"), str) or not donnees["nom"].strip():
        erreurs.append("`nom` manquant ou vide")
    champs = donnees.get("champs")
    if not isinstance(champs, list) or not champs:
        erreurs.append("`champs` manquant ou vide")
        champs = []
    for i, champ in enumerate(champs, 1):
        if not isinstance(champ, dict):
            erreurs.append(f"champ n°{i} : dictionnaire attendu")
            continue
        nom = champ.get("nom")
        if not isinstance(nom, str) or not NOM_CHAMP.match(nom):
            erreurs.append(f"champ n°{i} : `nom` en snake_case attendu (trouvé : {nom!r})")
        if champ.get("type") not in types:
            erreurs.append(f"champ {nom!r} : type {champ.get('type')!r} inconnu "
                           f"(types : {', '.join(sorted(types))})")

    if schema is not None:
        try:
            import jsonschema
            jsonschema.validate(donnees, schema)
        except ImportError:
            avertissements.append("jsonschema absent : validation complète non faite")
        except Exception as e:  # noqa: BLE001 — le détail du schéma n'est qu'un avertissement
            avertissements.append(f"schéma : {str(e).splitlines()[0][:160]}")
    return erreurs, avertissements


def main(arguments: list[str]) -> int:
    if not arguments:
        print(__doc__)
        return 2
    if arguments == ["--tous"]:
        fichiers = sorted(p for d in ("modules", "examples") for p in (RACINE / d).rglob("*.y*ml"))
    else:
        fichiers = [Path(a) for a in arguments if a.endswith((".yml", ".yaml"))]
    types = _types_connus()
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    total_erreurs = 0
    for chemin in fichiers:
        if not chemin.exists():
            continue  # fichier supprimé par la proposition
        erreurs, avertissements = verifier(chemin, types, schema)
        total_erreurs += len(erreurs)
        for e in erreurs:
            print(f"ERREUR  {chemin}: {e}")
        for a in avertissements:
            print(f"avert.  {chemin}: {a}")
    print(f"{len(fichiers)} fichier(s) vérifié(s), {total_erreurs} erreur(s) bloquante(s).")
    return 1 if total_erreurs else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
