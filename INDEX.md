# Index des 259 modules AZALPLUS

Catalogue auto-généré à partir des fichiers YAML.

**Catégories :** 34 · **Modules :** 259

## Sommaire

- [AZALIA](#azalia) — 4 modules
- [Achats](#achats) — 10 modules
- [Analytics](#analytics) — 4 modules
- [Appels d'Offres](#appels-d-offres) — 3 modules
- [Assurance](#assurance) — 2 modules
- [Autre](#autre) — 5 modules
- [BTP](#btp) — 8 modules
- [BTP — Marché public](#btp-marche-public) — 8 modules
- [CRM](#crm) — 9 modules
- [Comptabilité](#comptabilite) — 7 modules
- [Créateur](#createur) — 5 modules
- [Création d'entreprise](#creation-d-entreprise) — 1 modules
- [Finance](#finance) — 11 modules
- [Flotte](#flotte) — 7 modules
- [GED](#ged) — 3 modules
- [Immobilier](#immobilier) — 8 modules
- [Immobilier — Syndic](#immobilier-syndic) — 8 modules
- [Immobilier — Transaction](#immobilier-transaction) — 5 modules
- [Juridique](#juridique) — 1 modules
- [Marketing](#marketing) — 14 modules
- [Médical](#medical) — 14 modules
- [Paramètres](#parametres) — 37 modules
- [Pilotage](#pilotage) — 1 modules
- [Point de Vente](#point-de-vente) — 4 modules
- [Projets](#projets) — 13 modules
- [Qualité](#qualite) — 6 modules
- [RH](#rh) — 14 modules
- [SEO](#seo) — 6 modules
- [Site Web](#site-web) — 3 modules
- [Stock](#stock) — 6 modules
- [Support](#support) — 7 modules
- [Système](#systeme) — 1 modules
- [Trésorerie](#tresorerie) — 4 modules
- [Ventes](#ventes) — 20 modules

---

## AZALIA

- **Apprentissages AZALIA** (`azalia_apprentissages.yml`) — Mémoire d'apprentissage supervisée de l'orchestrateur AZALIA. Sert de RAG léger pour les futures prédictions d
- **Brouillons AZALIA** (`azalia_brouillons.yml`) — File d'attente des brouillons proposés par le personnel IA (validation humaine obligatoire)
- **Messages Assistant Direction** (`assistant_messages.yml`) — Historique des conversations avec l'assistant personnel direction (Marceau). Une ligne = un message (user ou a
- **Événements AZALIA** (`azalia_evenements.yml`) — Journal des événements traités par l'orchestrateur AZALIA (mail, formulaire, courrier…). Source de la boucle d

---

## Achats

- **Bons de Réception** (`bons_reception.yml`) — Bons de réception fournisseur — entrée marchandises (OCR + archivage AZALCOFFRE)
- **Catalogues Fournisseurs** (`catalogues_fournisseurs.yml`) — Import des catalogues prix depuis vos grossistes (Rexel, Cedeo, Richardson...)
- **Commandes Fournisseurs** (`commandes_fournisseurs.yml`) — Commandes aux fournisseurs
- **Demandes d'Achat** (`demandes_achat.yml`) — Demandes d'achat internes
- **Demandes de Prix** (`demandes_prix_fournisseurs.yml`) — Consultation des fournisseurs pour obtenir un prix avant commande
- **Facture fournisseur** (`achats.yml`) — Factures reçues des fournisseurs (factures d'achat). Upload PDF avec OCR : extraction auto raison sociale, SIR
- **Fournisseurs** (`fournisseurs.yml`) — Gestion des fournisseurs
- **Fournisseurs Favoris** (`fournisseurs_favoris.yml`) — Vos magasins en ligne préférés pour la recherche de prix
- **Groupe d'Achat** (`groupes_achat.yml`) — Groupements et centrales d'achat
- **Référentiel Prix** (`referentiel_prix.yml`) — Base de prix de référence alimentée par vos achats réels

---

## Analytics

- **Digest Mensuel** (`digest_mensuel.yml`) — Tableau de bord des KPIs mensuels de l'entreprise
- **Site Web Analytics** (`site_web_analytics.yml`) — Statistiques de visite et conversion de vos sites web
- **Site Web KPIs** (`site_web_kpis.yml`) — Configuration des KPIs par site web
- **Tableaux de Bord** (`bi.yml`) — Tableaux de bord, KPIs, analytics et Business Intelligence

---

## Appels d'Offres

- **Appels d'Offres** (`appels_offres.yml`) — Veille, analyse et réponse aux appels d'offres publics et privés
- **Kit de Candidature** (`kit_candidature.yml`) — Dossier permanent de candidature aux marchés publics (documents à jour)
- **Veille AO** (`veille_ao.yml`) — Tableau de bord de veille appels d'offres — pipeline et suivi

---

## Assurance

- **Polices d'Assurance** (`polices_assurance.yml`) — Gestion des polices d'assurance (RC Pro, Decennale, GLI, PNO)
- **Sinistres** (`sinistres.yml`) — Declaration et suivi des sinistres

---

## Autre

- **Biens Immobiliers** (`biens_immobiliers.yml`) — Biens immobiliers (alias)
- **Builder Blocs** (`builder_blocs.yml`) — Blocs de contenu des pages
- **Builder Pages** (`builder_pages.yml`) — Pages des sites web
- **Emails clients** (`emails_clients.yml`) — Journal des emails envoyés aux clients (devis, factures, relances)
- **Praticiens** (`med_praticiens.yml`) — Gestion des praticiens et de leur profil

---

## BTP

- **Chantiers** (`chantiers.yml`) — Gestion des chantiers
- **Chiffrage** (`chiffrage.yml`) — Chiffrage BTP : métrés, postes, main d'oeuvre, matériaux, sous-traitance
- **Dépense de chantier** (`depenses_chantier.yml`) — Dépenses imputées aux chantiers (suivi de marge)
- **Journal de chantier** (`journal_chantier.yml`) — Carnet de bord du chantier (météo, effectif, avancement, photos)
- **Matériel / outillage** (`materiel_outillage.yml`) — Parc matériel, outillage et EPI
- **Ouvrage** (`ouvrages.yml`) — Bibliothèque d'ouvrages et bordereau de prix
- **Pointage d'heures** (`pointages.yml`) — Pointage des heures par chantier
- **Situations de Travaux** (`situations_travaux.yml`) — Situations de travaux

---

## BTP — Marché public

- **Avenant** (`avenants.yml`) — Avenants aux marchés de travaux
- **DPGF** (`dpgf.yml`) — Décomposition du Prix Global et Forfaitaire (par lot et poste)
- **Décompte général définitif** (`dgd.yml`) — Décompte général définitif (DGD) de marché
- **Métré** (`metres.yml`) — Métré / quantitatif des ouvrages
- **PV de réception** (`pv_reception.yml`) — Procès-verbaux de réception de travaux
- **Poste DPGF** (`dpgf_postes.yml`) — Postes de décomposition de prix (DPGF)
- **Retenues de Garantie** (`retenues_garantie.yml`) — Gestion des retenues de garantie conformement a la Loi 71-584
- **Sous-traitant** (`sous_traitants.yml`) — Déclaration et suivi des sous-traitants (DC4)

---

## CRM

- **Affaires** (`affaires.yml`) — Affaires et projets clients
- **Affilieurs** (`affilieurs.yml`) — Affilieurs et partenaires
- **Apporteurs** (`apporteurs.yml`) — Gestion des apporteurs d'affaires et commissions
- **CRM** (`crm.yml`) — CRM complet: leads, opportunites, pipeline, marketing automation
- **Clients** (`clients.yml`) — Gestion des clients
- **Contacts** (`contacts.yml`) — Contacts clients
- **Opportunités** (`opportunites.yml`) — Gestion des opportunites commerciales
- **Prescripteurs** (`prescripteurs.yml`) — Prescripteurs et apporteurs
- **Prospection AZAL** (`crm_prospection.yml`) — CRM prospection automatique — appels, WhatsApp, conversions

---

## Comptabilité

- **Comptabilité** (`comptabilite.yml`) — Comptabilité complète: écritures, plan comptable, journaux, exercices, immobilisations, TVA, liasse fiscale
- **Exercices Comptables** (`exercices_comptables.yml`) — Exercices comptables
- **Journaux Comptables** (`journaux_comptables.yml`) — Journaux comptables
- **Mouvements de Crédit** (`mouvements_credit.yml`) — Mouvements de credit et debit comptables
- **Plan Comptable** (`plan_comptable.yml`) — Plan comptable
- **Règles de comptabilisation** (`comptabilisation_mapping.yml`) — Correspondance flux → comptes comptables. Modifiable par le comptable, sans toucher au code. Si vide, les comp
- **Sections Analytiques** (`sections_analytiques.yml`) — Sections analytiques

---

## Créateur

- **Demandes d'Accès** (`demandes_acces.yml`) — Gestion centralisee des demandes d'acces (gratuit et payant)
- **Journal de Conformité** (`compliance_log.yml`) — Journal des verifications de conformite legale des publications
- **Liste d'Attente** (`waitlist.yml`) — Liste d'attente pré-lancement AZALPLUS
- **Publications Magiques** (`publications_magiques.yml`) — Creez des publications virales en 3 clics, meme sans experience reseaux sociaux
- **Tokens Réseaux Sociaux** (`social_tokens.yml`) — Tokens OAuth2 des reseaux sociaux (usage interne)

---

## Création d'entreprise

- **Simulateur de Statut** (`simulateur_statut.yml`) — Trouver le statut juridique adapté à votre projet

---

## Finance

- **Avoirs** (`avoirs.yml`) — Gestion des avoirs clients et fournisseurs
- **Budget** (`budget.yml`) — Gestion budgetaire et previsions
- **Cautions** (`cautions.yml`) — Gestion des cautions et garanties bancaires
- **Comptes Bancaires** (`comptes_bancaires.yml`) — Comptes bancaires: intégrés, agrégés ou manuels
- **Mouvements Bancaires** (`mouvements_bancaires.yml`) — Mouvements bancaires: import, synchronisation et rapprochement
- **Organismes de Financement** (`organismes_financement.yml`) — Organismes de financement
- **Paiements** (`paiements.yml`) — Paiements
- **Paiements Open Banking** (`paiements_openbanking.yml`) — Paiements instantanes par virement bancaire (Open Banking)
- **Prévisions** (`previsions.yml`) — Previsions financieres
- **Recouvrement** (`recouvrement.yml`) — Suivi des impayés et envoi automatique de courriers de recouvrement via La Poste
- **Échéances de Paiement** (`echeances_paiement.yml`) — Échéances de paiement pour commandes et factures

---

## Flotte

- **Alertes flotte** (`alertes_flotte.yml`) — Alertes de la flotte vehicules
- **Carburant** (`carburant.yml`) — Suivi des pleins de carburant
- **Maintenance flotte** (`maintenance_flotte.yml`) — Suivi maintenance et entretien vehicules
- **Trajets** (`trajets.yml`) — Historique des trajets vehicules
- **Véhicules** (`vehicules.yml`) — Gestion de la flotte de vehicules, suivi GPS, maintenance
- **Zones géofencing** (`zones_geofencing.yml`) — Zones geographiques pour alertes vehicules
- **Équipements** (`equipements.yml`) — Gestion des equipements

---

## GED

- **Dossier GED** (`ged_dossiers.yml`) — Dossiers de la GED
- **GED** (`ged.yml`) — Gestion electronique de documents
- **Signature Électronique** (`signature_electronique.yml`) — Signature électronique de documents avec valeur légale

---

## Immobilier

- **Bail** (`baux.yml`) — Contrats de location (gérance)
- **Compte rendu de gérance** (`comptes_rendus_gerance.yml`) — Comptes rendus de gérance (reversement propriétaire)
- **Diagnostic immobilier** (`diagnostics_immobiliers.yml`) — Diagnostics techniques (DPE, amiante, plomb...)
- **Immobilier** (`immobilier.yml`) — Gestion locative
- **Mandat de gestion** (`mandats_gestion.yml`) — Mandats de gestion locative
- **Quittance** (`quittances.yml`) — Quittances de loyer
- **Régularisation de charges** (`regularisation_charges.yml`) — Régularisation annuelle des charges locatives
- **État des lieux** (`etats_des_lieux.yml`) — États des lieux d'entrée et de sortie

---

## Immobilier — Syndic

- **Appel de fonds** (`appels_fonds.yml`) — Appels de fonds de copropriété
- **Assemblée Générale** (`assemblees_generales.yml`) — Assemblées générales de copropriété
- **Copropriété** (`copropriete.yml`) — Gestion de coproprietes et syndic
- **Lot de copropriété** (`lots_copropriete.yml`) — Lots de copropriété (tantièmes)
- **Plan pluriannuel de travaux** (`plan_pluriannuel_travaux.yml`) — Travaux planifiés de copropriété (PPT, loi Climat 2021)
- **Pré-état daté** (`pre_etats_dates.yml`) — Pré-états datés (vente d'un lot de copropriété)
- **Répartition de charges** (`repartitions_charges.yml`) — Répartition des charges aux tantièmes
- **Résolution d'AG** (`resolutions_ag.yml`) — Résolutions votées en assemblée générale

---

## Immobilier — Transaction

- **Acquéreur** (`acquereurs.yml`) — Acquéreurs et recherches en cours
- **Compromis de vente** (`compromis.yml`) — Compromis et suivi jusqu'à l'acte
- **Mandat de vente** (`mandats_vente.yml`) — Mandats de vente immobilière
- **Notaires** (`notaires.yml`) — Notaires partenaires
- **Offre d'achat** (`offres_achat.yml`) — Offres d'achat (avant compromis)

---

## Juridique

- **Juridique** (`juridique.yml`) — Gestion juridique complète - Contrats, Contentieux, Corporate, Compliance, PI

---

## Marketing

- **Campagnes** (`campagnes.yml`) — Campagnes marketing
- **Campagnes CRM** (`crm_campagnes.yml`) — Campagnes marketing
- **Courriers postaux** (`courriers_postaux.yml`) — Historique des courriers postaux envoyés via MySendingBox (La Poste). 💎 Pour archivage légal NF Z42-013 sur 10
- **Messagerie** (`messagerie.yml`) — Messagerie interne entre utilisateurs, support et hotline créateur
- **Messages** (`messages.yml`) — Messages individuels dans les conversations
- **Parrainage** (`parrainage.yml`) — Programme de parrainage
- **Programmes d'Affiliation** (`programmes_affiliation.yml`) — Programmes d'affiliation
- **Répondeur IA** (`repondeur_ia.yml`) — Repondeur automatique intelligent
- **Secrétariat IA** (`secretariat_ia.yml`) — Assistant téléphonique IA - répond à vos appels quand vous êtes occupé
- **Sites Web** (`sites_web.yml`) — Gestion sites web et landing pages
- **Sondages** (`sondages.yml`) — Sondages et enquetes de satisfaction
- **email tracking** (`email_tracking.yml`) — Module email tracking
- **newsletters** (`newsletters.yml`) — Module newsletters
- **reseaux sociaux** (`reseaux_sociaux.yml`) — Module reseaux sociaux

---

## Médical

- **Acte médical** (`actes_medicaux.yml`) — Référentiel des actes tarifés (CCAM/NGAP)
- **Articles de Veille** (`med_articles_veille.yml`) — Veille médicale personnalisée
- **Certificat médical** (`certificats_medicaux.yml`) — Certificats médicaux
- **Consentements** (`med_consentements.yml`) — Consentements signés électroniquement (eIDAS)
- **Consultations** (`med_consultations.yml`) — Historique des consultations médicales
- **Documents** (`med_documents.yml`) — Coffre-fort médical chiffré (hébergement HDS requis pour données de santé) - Archivage 20 ans
- **Formulaires de Consentement** (`med_formulaires_consent.yml`) — Modèles de formulaires de consentement
- **Mutuelles** (`mutuelles.yml`) — Mutuelles et complementaires
- **Médical** (`medical.yml`) — Facturation médicale: FSE, tiers payant, SESAM-Vitale
- **Patients** (`med_patients.yml`) — Gestion des patients et de leur dossier médical
- **Praticiens** (`praticiens.yml`) — Praticiens medicaux
- **Prescriptions** (`prescriptions.yml`) — Prescriptions medicales
- **Rendez-vous** (`rdv_medicaux.yml`) — Rendez-vous médicaux (agenda)
- **Vaccination** (`vaccinations.yml`) — Carnet de vaccination

---

## Paramètres

- **Administration Courrier** (`administration_courrier.yml`) — Configuration de l'envoi de courriers postaux automatiques via MySendingBox (La Poste)
- **Administration IA** (`administration_ia.yml`) — Configuration centrale des fournisseurs d'intelligence artificielle
- **Administration Intégrations** (`administration_integrations.yml`) — Configuration des services externes (téléphonie, SMS, paiement...)
- **Administration Mail** (`administration_mail.yml`) — Paramètres de connexion email (IMAP/SMTP)
- **Autocomplétion IA** (`autocompletion_ia.yml`) — Configuration de l'autocompletion intelligente par IA
- **Champs Personnalisés** (`champs_personnalises.yml`) — Configuration des champs personnalises par module
- **Commissions Plateforme** (`commissions_plateforme.yml`) — Commissions de plateforme sur les paiements
- **Commissions de Paiement** (`commissions_paiement.yml`) — Suivi des commissions à facturer mensuellement
- **Configuration Facturation** (`facturation_config.yml`) — Configuration facturation électronique par tenant
- **Configuration PDF** (`pdf_config.yml`) — Configuration de la mise en page des documents PDF (devis, factures)
- **Configuration Sync Odoo** (`sync_odoo_config.yml`) — Configuration de la synchronisation bidirectionnelle avec Odoo
- **Consentements** (`consentements.yml`) — Gestion des consentements clients conformement au RGPD
- **Correspondances Sync Odoo** (`sync_odoo_mapping.yml`) — Correspondance des enregistrements Odoo ↔ AZALPLUS
- **Demandes RGPD** (`rgpd.yml`) — Gestion des demandes relatives aux droits RGPD
- **Devises** (`devises.yml`) — Gestion des devises
- **Entreprise** (`entreprise.yml`) — Informations et parametres de votre entreprise
- **Favoris** (`favoris.yml`) — Marque-pages et raccourcis vers pages, enregistrements ou recherches
- **Formulaires de Consentement** (`formulaires_consent.yml`) — Formulaires de consentement RGPD
- **Import Odoo** (`import_odoo.yml`) — Import/Export depuis Odoo: clients, produits, factures, commandes
- **Import de Données** (`import_donnees.yml`) — Import de donnees depuis fichiers ou autres logiciels
- **Listes** (`sys_listes.yml`) — Listes et options dynamiques du système
- **Modèles Email** (`modeles_email.yml`) — Templates d'emails personnalisables
- **Multi-société** (`societes.yml`) — Activez si votre tenant gère plusieurs entités juridiques (groupe, filiales, holding+SCI). Sinon, utilisez « M
- **Notifications** (`notifications.yml`) — Notifications systeme et alertes utilisateur
- **Règles Autocomplétion** (`regles_autocompletion.yml`) — Configuration des regles d'autocompletion par champ
- **Rôle personnalisé** (`roles_personnalises.yml`) — Créez vos propres types d'utilisateurs (héritent d'un rôle de base)
- **Sauvegardes** (`sauvegardes.yml`) — Gestion des sauvegardes et restaurations
- **Site** (`sites.yml`) — Gestion des sites
- **Séquences** (`sequences.yml`) — Configuration des sequences de numerotation automatique
- **Tags** (`tags.yml`) — Systeme de tags pour organiser les entites. Les tags peuvent etre globaux ou specifiques a un module. Support 
- **Tokens Push** (`push_tokens.yml`) — Tokens de notifications push (FCM)
- **Utilisateurs** (`utilisateurs.yml`) — Utilisateurs du système
- **Webhooks** (`webhooks.yml`) — Configuration des webhooks pour integrations externes
- **Workflows** (`workflows.yml`) — Configuration des workflows automatiques
- **audit log** (`audit_log.yml`) — Module audit log
- **conformite rapports** (`conformite_rapports.yml`) — Module conformite rapports
- **Établissements** (`etablissements.yml`) — Gestion des etablissements et sites

---

## Pilotage

- **Business Plan** (`business_plan.yml`) — Créer et gérer vos business plans

---

## Point de Vente

- **Caisse** (`caisse.yml`) — Point de vente (POS) conforme NF525
- **Mouvements de Caisse** (`caisse_mouvements.yml`) — Mouvements d'especes hors ventes
- **Sessions de Caisse** (`caisse_sessions.yml`) — Sessions de caisse avec gestion multi-caissiers
- **Tickets de Caisse** (`caisse_tickets.yml`) — Tickets de caisse conformes NF525

---

## Projets

- **Agenda** (`agenda.yml`) — Calendrier unifié : tâches, rappels, disponibilités et vue consolidée
- **Frais technicien** (`frais_technicien.yml`) — Notes de frais terrain du technicien
- **Interventions** (`interventions.yml`) — SAV: interventions, maintenances, équipements, garanties
- **Planning** (`planning.yml`) — Plannings
- **Portfolios de Projets** (`projets_portfolios.yml`) — Portfolios de projets
- **Programmes de Projets** (`projets_programmes.yml`) — Programmes de projets
- **Projets** (`projets.yml`) — PMO complet: portfolios, projets, agile, ressources, temps, EVM
- **Rapport_journalier** (`rapport_journalier.yml`) — Rapport d'activité journalier du technicien
- **Réunions** (`reunions.yml`) — Gestion des réunions, salles, participants et comptes-rendus
- **Salles de Réunion** (`salles_reunion.yml`) — Gestion des salles de réunion et équipements
- **Techniciens** (`techniciens.yml`) — Gestion des techniciens
- **Temps** (`temps.yml`) — Suivi du temps passé par employé et par projet
- **Équipes** (`equipes.yml`) — Equipes de travail

---

## Qualité

- **CAPA** (`qualite_capa.yml`) — Actions correctives et preventives
- **Conformité** (`conformite.yml`) — Conformite reglementaire
- **HACCP** (`haccp.yml`) — Hygiene alimentaire et tracabilite HACCP
- **Processus Qualité** (`qualite_processus.yml`) — Processus qualite
- **Qualité** (`qualite.yml`) — SMQ complet: ISO 9001, audits, NC, CAPA, SPC, FMEA, 8D
- **Risques** (`risques.yml`) — Gestion des risques

---

## RH

- **Accidents du Travail** (`accidents_travail.yml`) — Gestion des accidents du travail et maladies professionnelles
- **Congés** (`conges.yml`) — Congés, absences et soldes
- **Contentieux Sociaux** (`contentieux_social.yml`) — Gestion des contentieux et litiges sociaux
- **DUERP** (`duerp.yml`) — Document Unique d'Évaluation des Risques Professionnels
- **Départements** (`departements.yml`) — Organisation des departements
- **Employés** (`employes.yml`) — Gestion des employés
- **Formateurs** (`formateurs.yml`) — Formateurs
- **Formations** (`formation.yml`) — Gestion complète de la formation professionnelle
- **Notes de frais** (`notes_frais.yml`) — Gestion des notes de frais des employés
- **Paie** (`paie.yml`) — Gestion complète paie: bulletins, cotisations, DSN, absences
- **Recrutement** (`recrutement.yml`) — Gestion complète du recrutement (ATS)
- **Registres** (`registres.yml`) — Registres obligatoires de l'entreprise
- **Ressources Humaines** (`rh.yml`) — Gestion RH : employés, contrats, carrière, compétences
- **Élections CSE** (`elections_cse.yml`) — Gestion des élections professionnelles CSE

---

## SEO

- **Articles SEO** (`seo_articles.yml`) — Articles longs optimisés SEO + GEO générés par IA
- **Audits SEO** (`seo_audits.yml`) — Audits SEO + GEO (performance, accessibilité, citabilité IA)
- **Kit GEO** (`geo_kit_actions.yml`) — Plateformes a referencer pour etre visible Google + IA (ChatGPT, Perplexity)
- **Mots-clés SEO** (`seo_keywords.yml`) — Suggestions et tracking de mots-clés SEO / GEO
- **Query Fan-Out** (`seo_query_fanout.yml`) — Analyse de l'éclatement d'une requête en sous-requêtes IA
- **Visibilité IA** (`seo_ia_tracking.yml`) — Suivi des citations du domaine dans ChatGPT, Perplexity, Gemini...

---

## Site Web

- **Builder Sites** (`builder_sites.yml`) — Créez et gérez vos sites web professionnels
- **Configuration Site Web** (`site_web_config.yml`) — Paramètres globaux de votre site vitrine
- **Site Web** (`site_web.yml`) — Créez et gérez votre site vitrine professionnel sans coder

---

## Stock

- **Entrepôts** (`entrepots.yml`) — Gestion des entrepots
- **Inventaire** (`inventaire.yml`) — Sessions de comptage d'inventaire (mensuel/semestriel/annuel) — pour le stock courant des produits voir /ui/st
- **Inventaire de stock** (`inventaires_stock.yml`) — Sessions d'inventaire comptable : feuille de comptage des produits, écart théorique/compté, valorisation et éc
- **Points de Retrait** (`points_retrait.yml`) — Points de retrait Click & Collect
- **Réservations de stock** (`reservations_stock.yml`) — Journal des réservations de stock (ledger) — trace chaque réservation de produit par commande. Le compteur sto
- **Tournées** (`tournees.yml`) — Gestion des tournees

---

## Support

- **Articles Support** (`support_articles.yml`) — Base de connaissances
- **Assets IT** (`support_assets.yml`) — Gestion des assets IT
- **Demandes de Changement** (`support_changements.yml`) — Gestion des changements
- **Problèmes** (`support_problemes.yml`) — Gestion des problemes
- **SLA** (`support_slas.yml`) — Accords de niveau de service
- **Support** (`support.yml`) — Support client omnichannel: tickets, SLA, KB, chatbot, analytics
- **Tickets SAV** (`tickets_sav.yml`) — Tickets support et SAV

---

## Système

- **AzalschoolProgression** (`azalschool_progression.yml`) — AZAL School - progression et resultats des quiz

---

## Trésorerie

- **Connexions bancaires** (`banque_connexions.yml`) — Comptes bancaires connectés en open banking (Enable Banking)
- **Imports bancaires** (`imports_bancaires.yml`) — Journal des relevés bancaires importés
- **Paiement récurrent** (`paiements_recurrents.yml`) — Abonnements et prélèvements récurrents suivis
- **Soldes bancaires** (`soldes_historique.yml`) — Historique des soldes bancaires réels (1 point par compte et par jour)

---

## Ventes

- **Abonnements** (`abonnements.yml`) — Gestion des factures recurrentes / abonnements
- **Bons de Livraison** (`bons_livraison.yml`) — Bons de livraison
- **Commande client** (`commandes.yml`) — Commandes émises par les clients (suite à un devis accepté). Flux : Devis accepté → Commande → Bon de livraiso
- **Contrats** (`contrats.yml`) — Gestion des contrats clients et fournisseurs
- **Devis** (`devis.yml`) — Devis clients : création, envoi, suivi, signature électronique
- **Donneurs d'Ordre** (`donneur_ordre.yml`) — Gestion des donneurs d'ordre pour interventions et facturation
- **E-commerce** (`ecommerce.yml`) — Boutique en ligne et marketplace
- **Facture client** (`factures.yml`) — Factures émises aux clients : édition, envoi, suivi, relances, paiements, Factur-X / Chorus Pro / Réforme 2026
- **Location de Matériel** (`location_materiel.yml`) — Location de materiel et equipements
- **Marketplace B2B** (`marketplace_btob.yml`) — Rapports et etudes de marche a vendre
- **Marketplaces** (`marketplaces.yml`) — Connexions aux marketplaces
- **Paiements TPE** (`pos_payments.yml`) — Paiements par terminal de paiement (TPE) et Tap to Pay
- **Produits** (`produits.yml`) — Gestion des produits et services
- **Programmes de Fidélité** (`programmes_fidelite.yml`) — Programmes de fidelite clients
- **Promotions** (`promotions.yml`) — Gestion des promotions et offres
- **Salons** (`salons.yml`) — Salons et evenements
- **Scripts de Vente** (`scripts_vente.yml`) — Scripts et argumentaires
- **Tarifs Donneur d'Ordre** (`tarifs_donneur_ordre.yml`) — Grille tarifaire par donneur d'ordre et tranche horaire
- **Vendeurs Tiers** (`vendeurs_tiers.yml`) — Vendeurs tiers et revendeurs
- **Ventes** (`ventes.yml`) — Ventes: devis, factures, avoirs, BL, paiements

