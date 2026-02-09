# Mettre Pool Filtration Manager sur GitHub

## 🎯 Résumé en 3 étapes

1. **Créer le repo** sur https://github.com/new (nom: `pool-filtration-manager`, Public, sans README)
2. **Lancer le script** : `./init_git.sh VOTRE_USERNAME` puis `git push -u origin main`
3. **Créer une release** v1.0.0 sur GitHub

## 📦 Structure du repository

Votre repository contiendra :

```
pool-filtration-manager/
├── .github/
│   ├── workflows/
│   │   └── validate.yml          # Validation automatique
│   └── ISSUE_TEMPLATE/           # Templates pour issues
├── custom_components/
│   └── pool_filtration_manager/  # Code de l'intégration
│       ├── __init__.py
│       ├── config_flow.py
│       ├── const.py
│       ├── sensor.py
│       ├── switch.py
│       ├── manifest.json
│       ├── hacs.json
│       ├── strings.json
│       └── translations/
│           └── fr.json
├── .gitignore
├── LICENSE
├── README.md
├── INSTALLATION.md
├── AUTOMATIONS.md
└── init_git.sh
```

## 🔧 Commandes détaillées

### Sans le script automatique

```bash
cd pool_filtration_manager

# Remplacer USERNAME dans manifest.json
sed -i 's/@yourusername/@VOTRE_USERNAME/g' custom_components/pool_filtration_manager/manifest.json
sed -i 's|https://github.com/yourusername|https://github.com/VOTRE_USERNAME|g' custom_components/pool_filtration_manager/manifest.json

# Init Git
git init
git add .
git commit -m "Initial commit - Pool Filtration Manager v1.0.0"
git branch -M main
git remote add origin https://github.com/VOTRE_USERNAME/pool-filtration-manager.git
git push -u origin main
```

### Avec le script automatique (recommandé)

```bash
cd pool_filtration_manager
chmod +x init_git.sh
./init_git.sh VOTRE_USERNAME
git push -u origin main
```

## 📋 Après la publication

### Activer les fonctionnalités GitHub

Sur votre repository GitHub → **Settings** :

- ✅ **Issues** (pour les bugs)
- ✅ **Discussions** (pour les questions)
- ✅ **Actions** (pour la validation auto)

### URL d'installation pour vos utilisateurs

```
https://github.com/VOTRE_USERNAME/pool-filtration-manager
```

Les utilisateurs ajoutent cette URL dans HACS → Custom repositories.

## 🎨 Badges pour le README

Ajoutez ces badges au début de votre README.md :

```markdown
[![hacs_badge](https://img.shields.io/badge/HACS-Custom-orange.svg)](https://github.com/custom-components/hacs)
[![GitHub Release](https://img.shields.io/github/release/VOTRE_USERNAME/pool-filtration-manager.svg)](https://github.com/VOTRE_USERNAME/pool-filtration-manager/releases)
[![License](https://img.shields.io/github/license/VOTRE_USERNAME/pool-filtration-manager.svg)](LICENSE)
```

## 🔄 Workflow de mise à jour

1. Faire vos modifications
2. Modifier le numéro de version dans `manifest.json`
3. Commit et push :
   ```bash
   git add .
   git commit -m "v1.1.0 - Description des changements"
   git push
   ```
4. Créer une nouvelle release sur GitHub avec le même tag (v1.1.0)

## ✅ Checklist avant publication

- [ ] Le manifest.json contient le bon username GitHub
- [ ] Les URLs pointent vers le bon repository
- [ ] La version est correcte (1.0.0)
- [ ] Le code a été testé dans Home Assistant
- [ ] Le README.md est complet
- [ ] LICENSE est présent
- [ ] .gitignore est configuré

## 📚 Documentation complète

- **GITHUB_SETUP.md** : Guide détaillé étape par étape
- **INSTALLATION.md** : Guide d'installation pour les utilisateurs
- **AUTOMATIONS.md** : Exemples d'automatisations

## 💡 Conseils

- Utilisez des **messages de commit clairs** (en anglais de préférence)
- Créez des **releases** pour chaque version importante
- Répondez aux **issues** et **pull requests**
- Mettez à jour la **documentation** régulièrement

## ❓ Support

Si vous rencontrez des problèmes :
- Vérifiez que Git est installé : `git --version`
- Vérifiez que vous êtes dans le bon dossier
- Assurez-vous d'avoir créé le repository sur GitHub avant de pousser
- Consultez les logs : `git status` et `git log`

---

**Prêt ?** Lancez `./init_git.sh VOTRE_USERNAME` et c'est parti ! 🚀
