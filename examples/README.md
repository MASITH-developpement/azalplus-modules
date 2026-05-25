# Exemples annotés

Modules YAML d'exemple, commentés en détail, pour comprendre la philosophie no-code d'AZALPLUS.

| Fichier | Niveau | Ce qu'il démontre |
|---|---|---|
| [`01_simple_clients.yml`](01_simple_clients.yml) | Débutant | Module minimal : champs, types, validations, sections, liste |
| [`02_advanced_factures.yml`](02_advanced_factures.yml) | Avancé | Workflow (état), suites payantes, relations, permissions RBAC |

## À retenir

Chaque YAML produit automatiquement :

1. **Table PostgreSQL** (`azalplus.{nom_module}`) avec `tenant_id`, audit trail, contraintes
2. **API REST CRUD** sous `/api/v1/{nom_module}/*` (8+ endpoints)
3. **Interface HTML** (liste paginée, formulaire, détail, recherche)
4. **Validations** Pydantic strictes
5. **Workflows** (transitions d'état)
6. **Filtrage multi-tenant** automatique
7. **Audit log** de chaque modification

**Pas une ligne de Python à écrire.** C'est l'essence du no-code AZALPLUS.

## Validation locale

```bash
# Vérifier qu'un YAML parse correctement
python3 -c "import yaml; yaml.safe_load(open('01_simple_clients.yml')); print('OK')"

# Valider contre le JSON Schema (nécessite jsonschema)
pip install jsonschema pyyaml
python3 -c "
import yaml, json, jsonschema
data = yaml.safe_load(open('01_simple_clients.yml'))
schema = json.load(open('../schemas/module.schema.json'))
jsonschema.validate(data, schema)
print('OK — module valide')
"
```
