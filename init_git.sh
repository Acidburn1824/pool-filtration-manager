#!/bin/bash

# Script d'initialisation Git pour Pool Filtration Manager
# Usage: ./init_git.sh VOTRE_USERNAME

set -e

# Couleurs pour l'affichage
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Vérification des arguments
if [ $# -eq 0 ]; then
    echo -e "${RED}Erreur: Veuillez fournir votre username GitHub${NC}"
    echo "Usage: ./init_git.sh VOTRE_USERNAME"
    exit 1
fi

USERNAME=$1
REPO_NAME="pool-filtration-manager"

echo -e "${GREEN}🌊 Initialisation du repository Pool Filtration Manager${NC}"
echo -e "${YELLOW}Username GitHub: ${USERNAME}${NC}"
echo ""

# 1. Mise à jour des URLs dans manifest.json
echo -e "${YELLOW}📝 Mise à jour de manifest.json...${NC}"
sed -i.bak "s/@yourusername/@${USERNAME}/g" custom_components/pool_filtration_manager/manifest.json
sed -i.bak "s/yourusername/${USERNAME}/g" custom_components/pool_filtration_manager/manifest.json
rm -f custom_components/pool_filtration_manager/manifest.json.bak

# 2. Mise à jour des URLs dans info.md
echo -e "${YELLOW}📝 Mise à jour de info.md...${NC}"
sed -i.bak "s/VOTRE_USERNAME/${USERNAME}/g" custom_components/pool_filtration_manager/info.md
rm -f custom_components/pool_filtration_manager/info.md.bak

# 3. Mise à jour du README.md
echo -e "${YELLOW}📝 Mise à jour de README.md...${NC}"
sed -i.bak "s/VOTRE_USERNAME/${USERNAME}/g" README.md
rm -f README.md.bak

# 4. Initialisation Git
if [ ! -d .git ]; then
    echo -e "${YELLOW}🔧 Initialisation de Git...${NC}"
    git init
    git branch -M main
else
    echo -e "${GREEN}✅ Repository Git déjà initialisé${NC}"
fi

# 5. Ajout du remote
echo -e "${YELLOW}🔗 Configuration du remote GitHub...${NC}"
if git remote get-url origin &> /dev/null; then
    echo -e "${YELLOW}⚠️  Remote 'origin' existe déjà, mise à jour...${NC}"
    git remote set-url origin "https://github.com/${USERNAME}/${REPO_NAME}.git"
else
    git remote add origin "https://github.com/${USERNAME}/${REPO_NAME}.git"
fi

# 6. Premier commit
echo -e "${YELLOW}📦 Préparation du premier commit...${NC}"
git add .

if git diff-index --quiet HEAD -- 2>/dev/null; then
    echo -e "${GREEN}✅ Aucun changement à commiter${NC}"
else
    echo -e "${YELLOW}💾 Création du commit initial...${NC}"
    git commit -m "feat: initial release v1.0.0

- Calcul automatique du temps de filtration basé sur la température
- Gestion intelligente des heures creuses
- Configuration UI complète avec Home Assistant
- Planification automatique HC/HP
- Traductions françaises
- Documentation complète

Features:
- Auto filtration time calculation (water temp / 2)
- Off-peak hours optimization
- Intelligent scheduling
- Temperature-based adjustments
- Full UI configuration
- French translations"
fi

# 7. Création du tag
echo -e "${YELLOW}🏷️  Création du tag v1.0.0...${NC}"
if git tag -l "v1.0.0" | grep -q "v1.0.0"; then
    echo -e "${YELLOW}⚠️  Tag v1.0.0 existe déjà${NC}"
else
    git tag -a v1.0.0 -m "Version 1.0.0 - Initial Release

First stable release of Pool Filtration Manager

Features:
- Automatic filtration time calculation
- Off-peak hours management
- Temperature-based adjustments
- UI configuration
- French translations"
fi

echo ""
echo -e "${GREEN}✅ Configuration Git terminée!${NC}"
echo ""
echo -e "${YELLOW}📋 Prochaines étapes:${NC}"
echo ""
echo "1. Créez le repository sur GitHub:"
echo -e "   ${GREEN}https://github.com/new${NC}"
echo -e "   Nom: ${YELLOW}${REPO_NAME}${NC}"
echo ""
echo "2. Poussez votre code:"
echo -e "   ${GREEN}git push -u origin main${NC}"
echo -e "   ${GREEN}git push origin v1.0.0${NC}"
echo ""
echo "3. Créez une release sur GitHub:"
echo -e "   ${GREEN}https://github.com/${USERNAME}/${REPO_NAME}/releases/new${NC}"
echo -e "   Tag: ${YELLOW}v1.0.0${NC}"
echo ""
echo "4. Ajoutez à HACS (custom repository):"
echo -e "   URL: ${GREEN}https://github.com/${USERNAME}/${REPO_NAME}${NC}"
echo ""
echo -e "${GREEN}🎉 Bonne chance avec votre projet!${NC}"
