# Guide de publication sur GitHub

Ce guide vous aide à publier votre intégration Pool Filtration Manager sur GitHub et à la rendre disponible via HACS.

## 📋 Prérequis

1. Un compte GitHub
2. Git installé sur votre machine
3. Les fichiers de l'intégration prêts

## 🚀 Étape 1 : Créer le repository GitHub

### 1.1 Créer le repository

1. Allez sur [GitHub](https://github.com)
2. Cliquez sur le bouton **"+"** en haut à droite → **"New repository"**
3. Remplissez les informations :
   - **Repository name** : `pool-filtration-manager` (ou `hass-pool-filtration`)
   - **Description** : `🌊 Home Assistant integration for automatic pool filtration management based on water temperature and off-peak hours`
   - **Visibility** : Public (requis pour HACS)
   - ☑️ Cochez **"Add a README file"** (on écrasera après)
   - **License** : MIT License
   - ☑️ Cochez **"Add .gitignore"** → Choisir "Python"

4. Cliquez sur **"Create repository"**

### 1.2 Cloner le repository

```bash
# Clonez votre nouveau repository
git clone https://github.com/VOTRE_USERNAME/pool-filtration-manager.git
cd pool-filtration-manager
```

## 📂 Étape 2 : Structurer le repository

### 2.1 Structure recommandée

Votre repository doit avoir cette structure :

```
pool-filtration-manager/
├── custom_components/
│   └── pool_filtration_manager/
│       ├── __init__.py
│       ├── config_flow.py
│       ├── const.py
│       ├── switch.py
│       ├── sensor.py
│       ├── manifest.json
│       ├── strings.json
│       ├── hacs.json
│       └── translations/
│           └── fr.json
├── .gitignore
├── LICENSE
├── README.md
├── INSTALLATION.md
├── AUTOMATIONS.md
└── CONTRIBUTING.md
```

### 2.2 Copier vos fichiers

```bash
# Créez la structure
mkdir -p custom_components

# Copiez tous vos fichiers
cp -r /path/to/pool_filtration_manager custom_components/

# Copiez les fichiers racine
cp /path/to/.gitignore .
cp /path/to/LICENSE .
cp /path/to/README.md .
cp /path/to/INSTALLATION.md .
cp /path/to/AUTOMATIONS.md .
cp /path/to/CONTRIBUTING.md .
```

## 📝 Étape 3 : Mettre à jour les fichiers

### 3.1 Modifier manifest.json

Mettez à jour le `manifest.json` avec votre username GitHub :

```json
{
  "domain": "pool_filtration_manager",
  "name": "Pool Filtration Manager",
  "codeowners": ["@VOTRE_USERNAME"],
  "documentation": "https://github.com/VOTRE_USERNAME/pool-filtration-manager",
  "issue_tracker": "https://github.com/VOTRE_USERNAME/pool-filtration-manager/issues",
  "version": "1.0.0"
}
```

### 3.2 Créer info.md (pour HACS)

Créez `custom_components/pool_filtration_manager/info.md` :

```markdown
# Pool Filtration Manager

Gestion automatique de la filtration de piscine pour Home Assistant.

## Fonctionnalités

- ⏱️ Calcul automatique du temps de filtration basé sur la température
- ⚡ Optimisation avec les heures creuses
- 🌡️ Ajustement selon température extérieure
- 📊 Planification intelligente HC/HP

## Installation

Voir [INSTALLATION.md](https://github.com/VOTRE_USERNAME/pool-filtration-manager/blob/main/INSTALLATION.md)

## Configuration

1. Ajoutez l'intégration via Configuration → Intégrations
2. Sélectionnez vos capteurs de température
3. Configurez vos heures creuses
4. Activez le switch de filtration automatique

Pour plus de détails, consultez la [documentation complète](https://github.com/VOTRE_USERNAME/pool-filtration-manager).
```

## 🏷️ Étape 4 : Premier commit

```bash
# Ajoutez tous les fichiers
git add .

# Créez le premier commit
git commit -m "feat: initial release v1.0.0

- Calcul automatique du temps de filtration
- Gestion des heures creuses
- Configuration UI complète
- Traductions françaises"

# Poussez vers GitHub
git push origin main
```

## 🔖 Étape 5 : Créer une release

### 5.1 Via l'interface GitHub

1. Allez sur votre repository GitHub
2. Cliquez sur **"Releases"** (à droite)
3. Cliquez sur **"Create a new release"**
4. Remplissez :
   - **Tag** : `v1.0.0` (créez le tag)
   - **Release title** : `v1.0.0 - Initial Release`
   - **Description** :
     ```markdown
     # 🌊 Pool Filtration Manager v1.0.0
     
     Première version de Pool Filtration Manager !
     
     ## ✨ Fonctionnalités
     
     - ⏱️ Calcul automatique du temps de filtration
     - ⚡ Gestion optimisée des heures creuses
     - 🌡️ Ajustement selon température eau et extérieure
     - 📊 Planning intelligent HC/HP
     - 🇫🇷 Interface en français
     
     ## 📦 Installation
     
     Via HACS (recommandé) ou installation manuelle.
     Voir [INSTALLATION.md](INSTALLATION.md)
     
     ## 🔧 Configuration requise
     
     - Home Assistant 2024.1.0+
     - Capteur température d'eau
     - Switch de contrôle pompe
     
     ## 📚 Documentation
     
     - [README](README.md)
     - [Guide d'installation](INSTALLATION.md)
     - [Exemples d'automatisations](AUTOMATIONS.md)
     ```

5. Cliquez sur **"Publish release"**

### 5.2 Via la ligne de commande

```bash
# Créez un tag
git tag -a v1.0.0 -m "Initial release v1.0.0"

# Poussez le tag
git push origin v1.0.0
```

Puis créez la release via l'interface web.

## 📦 Étape 6 : Ajouter à HACS

### 6.1 Méthode 1 : Repository personnalisé (immédiat)

Les utilisateurs peuvent ajouter votre intégration immédiatement :

1. Dans Home Assistant → HACS → Integrations
2. Menu (⋮) → Custom repositories
3. URL : `https://github.com/VOTRE_USERNAME/pool-filtration-manager`
4. Catégorie : Integration
5. Cliquez sur "Add"

### 6.2 Méthode 2 : Soumettre à HACS (officiel)

Pour être dans le store HACS officiel :

1. Allez sur https://github.com/hacs/default
2. Créez une issue "Add repository"
3. Remplissez le template avec les infos de votre repo
4. Attendez la validation (peut prendre quelques jours)

**Prérequis pour HACS officiel** :
- ✅ Repository public
- ✅ Fichier `hacs.json` présent
- ✅ Releases avec tags sémantiques (v1.0.0)
- ✅ Documentation (README)
- ✅ Code de qualité
- ✅ License open source

## 🎯 Étape 7 : Badges et README amélioré

Ajoutez des badges à votre README :

```markdown
# Pool Filtration Manager

[![GitHub Release][releases-shield]][releases]
[![GitHub Activity][commits-shield]][commits]
[![License][license-shield]](LICENSE)
[![hacs][hacsbadge]][hacs]

![Project Maintenance][maintenance-shield]
[![Community Forum][forum-shield]][forum]

_Intégration pour gérer automatiquement la filtration de votre piscine._

[releases-shield]: https://img.shields.io/github/release/VOTRE_USERNAME/pool-filtration-manager.svg?style=for-the-badge
[releases]: https://github.com/VOTRE_USERNAME/pool-filtration-manager/releases
[commits-shield]: https://img.shields.io/github/commit-activity/y/VOTRE_USERNAME/pool-filtration-manager.svg?style=for-the-badge
[commits]: https://github.com/VOTRE_USERNAME/pool-filtration-manager/commits/main
[license-shield]: https://img.shields.io/github/license/VOTRE_USERNAME/pool-filtration-manager.svg?style=for-the-badge
[hacs]: https://github.com/hacs/integration
[hacsbadge]: https://img.shields.io/badge/HACS-Custom-orange.svg?style=for-the-badge
[forum-shield]: https://img.shields.io/badge/community-forum-brightgreen.svg?style=for-the-badge
[forum]: https://community.home-assistant.io/
[maintenance-shield]: https://img.shields.io/badge/maintainer-VOTRE_NOM-blue.svg?style=for-the-badge
```

## 🔄 Étape 8 : Mises à jour futures

Pour publier une nouvelle version :

```bash
# 1. Modifiez le code
# 2. Mettez à jour la version dans manifest.json
# 3. Commitez les changements
git add .
git commit -m "feat: nouvelle fonctionnalité"
git push

# 4. Créez un nouveau tag
git tag -a v1.1.0 -m "Version 1.1.0"
git push origin v1.1.0

# 5. Créez une nouvelle release sur GitHub
```

## 📊 Étape 9 : Gestion du projet

### Issues templates

Créez `.github/ISSUE_TEMPLATE/bug_report.md` :

```markdown
---
name: Bug Report
about: Signaler un bug
title: '[BUG] '
labels: bug
---

**Description du bug**
Description claire du problème.

**Version**
- Home Assistant : 
- Pool Filtration Manager : 

**Configuration**
```yaml
# Votre configuration (masquez les données sensibles)
```

**Logs**
```
# Logs pertinents
```

**Étapes pour reproduire**
1. 
2. 
3. 

**Comportement attendu**
Ce qui devrait se passer.
```

### GitHub Actions (optionnel)

Créez `.github/workflows/validate.yml` :

```yaml
name: Validate

on:
  push:
  pull_request:

jobs:
  validate:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v3
      - name: HACS validation
        uses: hacs/action@main
        with:
          category: integration
```

## ✅ Checklist finale

Avant de publier :

- [ ] Tous les fichiers sont commités
- [ ] Le `manifest.json` est à jour avec votre URL GitHub
- [ ] Le `README.md` contient votre username
- [ ] Une release v1.0.0 est créée
- [ ] Le `hacs.json` est présent
- [ ] La LICENSE est présente
- [ ] Le `.gitignore` exclut les fichiers sensibles
- [ ] La documentation est complète
- [ ] Les traductions sont présentes

## 🎉 C'est fait !

Votre intégration est maintenant disponible sur GitHub !

**URL de votre intégration** :
```
https://github.com/VOTRE_USERNAME/pool-filtration-manager
```

**Partage** :
- Forum Home Assistant : https://community.home-assistant.io/
- Reddit r/homeassistant
- Discord Home Assistant

## 📞 Support

Pour toute question sur GitHub :
- Issues pour les bugs
- Discussions pour les questions
- Pull Requests pour les contributions
