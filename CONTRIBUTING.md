# Contribuer à azalplus-modules

Merci de vouloir enrichir AZALPLUS. Ce dépôt rassemble les modules métier, chacun écrit dans un fichier YAML : factures, clients, stock, planning, etc. Le moteur AZALPLUS lit chaque fichier et en tire une application complète : table, API, écrans et workflows. Pour ajouter un métier, il n'y a pas de code à écrire, seulement un fichier YAML à décrire.

Ce guide explique quoi proposer, comment le proposer et comment votre proposition sera relue.

---

## Ce que vous pouvez proposer

| Contribution | Exemple |
|---|---|
| Un **nouveau module métier** | `modules/cave_a_vin.yml` pour un caviste |
| Une **amélioration** d'un module | un champ manquant, une option de liste, une étape de workflow |
| Une **correction** | une faute, une description floue, un type de champ inadapté |
| Un **exemple annoté** | dans `examples/`, pour expliquer une notion |
| Un **signalement** | un ticket « Proposer un module » ou « Signaler un problème » |

Pas sûr que votre idée ait sa place ? Ouvrez d'abord un ticket : on en discute avant que vous écriviez quoi que ce soit.

---

## Comment proposer

1. **Forkez** le dépôt et créez une branche : `module/cave-a-vin`, `correction/factures-tva`, etc.
2. **Écrivez ou modifiez** le fichier YAML (règles ci-dessous). Partez d'un exemple de [`examples/`](examples/).
3. **Vérifiez** votre fichier avant d'envoyer :
   ```bash
   pip install pyyaml jsonschema
   python3 scripts/valider_modules.py modules/cave_a_vin.yml
   ```
4. **Ajoutez** votre module à [`INDEX.md`](INDEX.md), dans la bonne catégorie.
5. **Ouvrez une demande de fusion** (pull request), remplissez la liste de contrôle qui s'affiche et acceptez l'[accord de contribution](ACCORD_CONTRIBUTION.md).

---

## Les règles d'un module

**Le fichier**
- Le nom est en `snake_case` : minuscules, chiffres et `_`, sans accents (`cave_a_vin.yml`).
- Il se place dans `modules/`, ou dans `examples/` pour un exemple.
- Le module a au moins un `nom` et des `champs`.
- Il respecte le [schéma](schemas/module.schema.json).

**Les champs**
- Le `nom` est en `snake_case` sans accents : il devient le nom de la colonne en base (`date_livraison`, pas `dateLivraison` ni `date_réception`).
- Le `type` est pris dans la liste du schéma : `text`, `textarea`, `number`, `entier`, `money`, `percent`, `date`, `datetime`, `boolean`, `select`, `multiselect`, `tags`, `relation`, `email`, `tel`, `url`, `json`, `file`, `image`, `signature`, `password`.
- Les libellés, les descriptions et les options sont **en français**.

**Le principe no-code**
- **Aucune liste écrite dans du code** : les choix d'un champ `select` vont dans `options:` du YAML.
- Une valeur qui contient `:` se met **entre guillemets** : `description: "Délai (heure:minute)"`.
- Le **multi-société** (`tenant_id`), l'**historique** et la **sécurité** sont ajoutés par le moteur. Il ne faut pas les décrire dans le module.

**Ce qui ne doit jamais être publié**
- Aucune **clé d'API**, aucun **jeton**, aucun **mot de passe** ni aucun **IBAN** : la vérification automatique les refuse.
- Aucune **donnée réelle** de client, de salarié ou de patient, même dans un exemple. Utilisez des valeurs fictives.
- Aucun contenu copié d'un logiciel ou d'un document sous une autre licence.

---

## La relecture

Aucune proposition n'entre dans le dépôt sans relecture.

1. **Vérification automatique.** À chaque demande de fusion, `scripts/valider_modules.py` vérifie les fichiers proposés : nom, YAML lisible, champs, types et absence de secret. Une erreur bloque la fusion. La comparaison complète avec le schéma ne donne que des avertissements.
2. **Relecture par le mainteneur.** Elle porte sur la pertinence métier, la cohérence avec les modules existants (pas de doublon), le respect du principe no-code et la qualité du français.
3. **Discussion.** Des changements peuvent vous être demandés dans la demande de fusion. Une proposition sans réponse pendant 30 jours peut être fermée.
4. **Intégration dans AZALPLUS.** Un module accepté ici n'est pas aussitôt en ligne. Il est d'abord essayé dans un environnement de test d'AZALPLUS, puis mis en production avec la version suivante.

---

## Licence de vos contributions

Ce dépôt est sous licence [GNU AGPL v3](LICENSE). Son principe : chacun peut utiliser les modules, mais une version modifiée qu'on distribue ou qu'on fait tourner en ligne doit être repartagée sous la même licence. Ce qu'on prend à la communauté, on le lui rend.

Pour qu'une contribution soit intégrée, il faut accepter l'**[accord de contribution](ACCORD_CONTRIBUTION.md)** en cochant la case de la demande de fusion. En résumé :
- vous restez propriétaire de votre travail ;
- il est publié ici sous AGPL v3, et il le restera ;
- vous autorisez aussi MASITH, l'éditeur d'AZALPLUS, à l'intégrer au logiciel AZALPLUS ;
- vous certifiez que c'est votre travail et qu'il ne contient ni donnée personnelle, ni secret, ni contenu protégé par un tiers.

---

## Bonne conduite

On s'adresse à chacun avec respect, en français de préférence. Les critiques portent sur les modules, jamais sur les personnes. Tout comportement insultant ou discriminatoire entraîne l'exclusion des échanges.

Une question ? Ouvrez un ticket, ou écrivez à `contact@azalplus.com`.
