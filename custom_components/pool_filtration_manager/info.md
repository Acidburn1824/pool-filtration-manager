# Pool Filtration Manager

[![GitHub Release][releases-shield]][releases]
[![License][license-shield]](LICENSE)

Gestion automatique et intelligente de la filtration de piscine pour Home Assistant.

## 🌊 Fonctionnalités

### Calcul automatique du temps de filtration
- Basé sur la température de l'eau (formule : T°/2)
- Ajustement selon la température extérieure
- Limites min/max configurables

### Optimisation heures creuses
- Privilégie la filtration pendant les heures creuses
- Répartition intelligente HC/HP (configurable de 0 à 100%)
- Planning automatique et optimisé

### Contrôle intelligent
- Gestion automatique de la pompe
- Planning adaptatif
- Suivi en temps réel

### Interface complète
- Configuration via l'UI Home Assistant
- Entités switch et sensor
- Attributs détaillés (planning, températures, etc.)

## 📦 Installation

### Via HACS (recommandé)

1. Ouvrez HACS
2. Cliquez sur "Integrations"
3. Menu (⋮) → "Custom repositories"
4. Ajoutez cette URL avec la catégorie "Integration"
5. Recherchez "Pool Filtration Manager"
6. Cliquez sur "Download"
7. Redémarrez Home Assistant

### Installation manuelle

1. Téléchargez la dernière release
2. Décompressez dans `/config/custom_components/pool_filtration_manager/`
3. Redémarrez Home Assistant

## ⚙️ Configuration

### Prérequis
- Capteur de température d'eau de piscine
- Switch pour contrôler la pompe
- (Optionnel) Capteur de température extérieure

### Étapes
1. Configuration → Intégrations
2. "+ Ajouter une intégration"
3. Recherchez "Pool Filtration Manager"
4. Suivez l'assistant :
   - Sélectionnez votre capteur de température d'eau
   - Sélectionnez votre capteur de température extérieure (optionnel)
   - Sélectionnez le switch de votre pompe
   - Configurez vos heures creuses (début/fin)
   - Définissez la priorité heures creuses (% du temps en HC)
   - Définissez les limites de filtration (min/max en heures)

## 🎯 Utilisation

### Entités créées

**Switch : Automatic Filtration**
- Active/désactive la gestion automatique
- Attributs disponibles :
  - `filtration_time_required` : Temps calculé nécessaire
  - `water_temperature` : Température actuelle de l'eau
  - `schedule` : Planning de filtration du jour
  - `off_peak_percentage` : % de temps en heures creuses

**Sensor : Required Filtration Time**
- Affiche le temps de filtration requis en heures
- Mis à jour toutes les 5 minutes

### Exemple d'automatisation

```yaml
automation:
  - alias: "Activer filtration piscine"
    trigger:
      - platform: time
        at: "06:00:00"
    action:
      - service: switch.turn_on
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration
```

### Carte Lovelace

```yaml
type: entities
title: Filtration Piscine
entities:
  - entity: switch.pool_filtration_manager_automatic_filtration
  - entity: sensor.pool_filtration_manager_required_filtration_time
  - type: attribute
    entity: switch.pool_filtration_manager_automatic_filtration
    attribute: schedule
    name: Planning
```

## 📚 Documentation complète

- [Installation détaillée](INSTALLATION.md)
- [Exemples d'automatisations](AUTOMATIONS.md)
- [Guide de contribution](CONTRIBUTING.md)

## 🐛 Signaler un bug

Ouvrez une [issue](../../issues) avec :
- Version de Home Assistant
- Version de l'intégration
- Logs pertinents
- Configuration (masquez les données sensibles)

## 💡 Proposer une fonctionnalité

Les suggestions sont les bienvenues ! Ouvrez une [issue](../../issues) pour en discuter.

## 🤝 Contribution

Les contributions sont bienvenues ! Consultez [CONTRIBUTING.md](CONTRIBUTING.md).

## 📄 Licence

MIT License - voir [LICENSE](LICENSE)

---

**Développé avec ❤️ pour la communauté Home Assistant**

[releases-shield]: https://img.shields.io/github/v/release/VOTRE_USERNAME/pool-filtration-manager?style=for-the-badge
[releases]: https://github.com/VOTRE_USERNAME/pool-filtration-manager/releases
[license-shield]: https://img.shields.io/github/license/VOTRE_USERNAME/pool-filtration-manager?style=for-the-badge
