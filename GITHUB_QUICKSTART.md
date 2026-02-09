# 🚀 Mise sur GitHub - Guide Ultra-Rapide

## Méthode Express (5 minutes)

### 1. Créer le repository sur GitHub
👉 https://github.com/new

- **Nom** : `pool-filtration-manager`
- **Description** : `Home Assistant integration for automatic pool filtration management`
- **Public** ✅
- **NE PAS** cocher "Initialize with README"
- Cliquer sur **"Create repository"**

### 2. Dans votre terminal

```bash
# Aller dans le dossier
cd pool_filtration_manager

# Initialiser et pousser (remplacez USERNAME par votre nom d'utilisateur GitHub)
chmod +x init_git.sh
./init_git.sh USERNAME

# Pousser vers GitHub
git push -u origin main
```

### 3. Créer une release

👉 Sur GitHub, aller dans votre repository → **Releases** → **Create a new release**

- **Tag** : `v1.0.0`
- **Title** : `v1.0.0 - Initial Release`
- **Description** :
  ```markdown
  ## Initial Release
  
  ### Features
  - ⏱️ Automatic filtration time calculation
  - ⚡ Off-peak hours optimization  
  - 🌡️ Temperature-based scheduling
  - 🔄 Automatic pump control
  ```
- Cliquer sur **"Publish release"**

## ✅ Terminé !

Votre integration est maintenant disponible sur GitHub !

### URL d'installation HACS
```
https://github.com/USERNAME/pool-filtration-manager
```

### Pour les utilisateurs

1. HACS → Integrations
2. Menu (⋮) → Custom repositories
3. Coller l'URL ci-dessus
4. Catégorie : **Integration**
5. Installer

## 🔄 Prochaines mises à jour

```bash
# Faire vos modifications
git add .
git commit -m "Description des changements"
git push

# Créer une nouvelle release sur GitHub (v1.1.0, etc.)
```

C'est tout ! 🎉
