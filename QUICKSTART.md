# 🚀 Quick Start Guide - GitHub

## Publication en 5 minutes

### 1. Créer le repository sur GitHub

```bash
# Allez sur https://github.com/new
# Nom: pool-filtration-manager
# Description: 🌊 Home Assistant integration for automatic pool filtration management
# Public ✓
# Add README ✓
# License: MIT ✓
# .gitignore: Python ✓
```

### 2. Cloner et configurer

```bash
# Clonez votre repository
git clone https://github.com/VOTRE_USERNAME/pool-filtration-manager.git
cd pool-filtration-manager

# Copiez les fichiers de l'intégration
cp -r /path/to/downloaded/pool_filtration_manager/* .

# Lancez le script d'initialisation
chmod +x init_git.sh
./init_git.sh VOTRE_USERNAME
```

### 3. Publier

```bash
# Poussez le code
git push -u origin main

# Poussez le tag
git push origin v1.0.0
```

### 4. Créer une release

1. Allez sur `https://github.com/VOTRE_USERNAME/pool-filtration-manager/releases/new`
2. Tag: `v1.0.0`
3. Title: `v1.0.0 - Initial Release`
4. Description: Copiez le contenu ci-dessous
5. Cliquez sur "Publish release"

```markdown
# 🌊 Pool Filtration Manager v1.0.0

Première version stable de Pool Filtration Manager !

## ✨ Fonctionnalités

- ⏱️ **Calcul automatique** du temps de filtration basé sur la température
- ⚡ **Optimisation heures creuses** : privilégie la filtration en HC
- 🌡️ **Ajustement intelligent** selon température eau et extérieure
- 📊 **Planning automatique** avec répartition HC/HP
- 🇫🇷 **Interface française** complète
- 🎨 **Configuration UI** intuitive

## 📦 Installation

### Via HACS
1. HACS → Integrations → Menu (⋮) → Custom repositories
2. URL: `https://github.com/VOTRE_USERNAME/pool-filtration-manager`
3. Catégorie: Integration
4. Recherchez "Pool Filtration Manager" et installez

### Manuelle
1. Téléchargez `pool_filtration_manager.zip`
2. Décompressez dans `/config/custom_components/`
3. Redémarrez Home Assistant

## 🔧 Configuration

1. Configuration → Intégrations → + Ajouter
2. Recherchez "Pool Filtration Manager"
3. Suivez l'assistant de configuration

## 📚 Documentation

- [README](README.md) - Vue d'ensemble
- [INSTALLATION.md](INSTALLATION.md) - Installation détaillée
- [AUTOMATIONS.md](AUTOMATIONS.md) - Exemples d'automatisations

## 🐛 Support

- [Issues](https://github.com/VOTRE_USERNAME/pool-filtration-manager/issues)
- [Forum Home Assistant](https://community.home-assistant.io/)

---

**Première installation ?** Consultez le [guide d'installation](INSTALLATION.md)
```

### 5. Tester l'installation HACS

```bash
# Dans Home Assistant
HACS → Integrations → Menu → Custom repositories
URL: https://github.com/VOTRE_USERNAME/pool-filtration-manager
Catégorie: Integration
```

## ✅ Checklist de publication

- [ ] Repository créé sur GitHub (public)
- [ ] Fichiers copiés et organisés
- [ ] Script `init_git.sh` exécuté avec votre username
- [ ] Code poussé vers GitHub (`git push -u origin main`)
- [ ] Tag créé et poussé (`git push origin v1.0.0`)
- [ ] Release créée sur GitHub
- [ ] Testé l'installation via HACS (custom repository)

## 🎯 URLs importantes

Remplacez `VOTRE_USERNAME` par votre username GitHub :

- **Repository** : `https://github.com/VOTRE_USERNAME/pool-filtration-manager`
- **Releases** : `https://github.com/VOTRE_USERNAME/pool-filtration-manager/releases`
- **Issues** : `https://github.com/VOTRE_USERNAME/pool-filtration-manager/issues`
- **HACS URL** : `https://github.com/VOTRE_USERNAME/pool-filtration-manager`

## 📢 Partager votre projet

Une fois publié, vous pouvez partager sur :

- **Forum Home Assistant** : https://community.home-assistant.io/c/projects/
- **Reddit** : r/homeassistant
- **Discord** : Home Assistant Community
- **Twitter** : #HomeAssistant

## 🔄 Mises à jour futures

Pour publier une nouvelle version :

```bash
# 1. Modifiez le code
# 2. Mettez à jour la version dans manifest.json (ex: 1.1.0)

# 3. Commitez
git add .
git commit -m "feat: nouvelle fonctionnalité"

# 4. Tag
git tag -a v1.1.0 -m "Version 1.1.0"

# 5. Push
git push
git push origin v1.1.0

# 6. Créez une release sur GitHub avec le tag v1.1.0
```

## ❓ Problèmes courants

### "Repository not found"
→ Vérifiez que le repository est public

### "HACS ne trouve pas l'intégration"
→ Vérifiez que `hacs.json` est présent dans `custom_components/pool_filtration_manager/`

### "Validation failed"
→ Consultez les logs GitHub Actions pour voir l'erreur

## 📞 Besoin d'aide ?

- Consultez [GITHUB_SETUP.md](GITHUB_SETUP.md) pour le guide détaillé
- Ouvrez une issue sur le repository
- Demandez sur le forum Home Assistant

---

**Bonne publication ! 🎉**
