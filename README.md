# Pool Filtration Manager

Une intégration Home Assistant pour gérer automatiquement la filtration de votre piscine en fonction de la température de l'eau et des heures creuses.

## Fonctionnalités

- ⏱️ **Calcul automatique du temps de filtration** basé sur la température de l'eau (règle : température / 2)
- 🌡️ **Ajustement selon la température extérieure** pour optimiser la filtration
- ⚡ **Gestion des heures creuses** : privilégie la filtration pendant les heures creuses (configurable)
- 📊 **Planification intelligente** : répartit la filtration entre HC et HP selon vos préférences
- 🔄 **Contrôle automatique** de votre pompe de piscine

## Installation

### Via HACS (recommandé)

1. Ouvrez HACS dans Home Assistant
2. Cliquez sur "Integrations"
3. Cliquez sur les trois points en haut à droite et sélectionnez "Custom repositories"
4. Ajoutez l'URL de ce repository avec la catégorie "Integration"
5. Cliquez sur "Install"
6. Redémarrez Home Assistant

### Installation manuelle

1. Copiez le dossier `pool_filtration_manager` dans votre dossier `custom_components`
2. Redémarrez Home Assistant

## Configuration

### Via l'interface utilisateur

1. Allez dans Configuration → Intégrations
2. Cliquez sur "+ Ajouter une intégration"
3. Recherchez "Pool Filtration Manager"
4. Suivez l'assistant de configuration :
   - **Capteur de température de l'eau** : Sélectionnez votre capteur de température d'eau de piscine
   - **Capteur de température extérieure** (optionnel) : Pour l'ajustement selon météo
   - **Switch de la pompe** : L'entité qui contrôle votre pompe
   - **Heure de début HC** : Heure de début des heures creuses (ex: 02:00)
   - **Heure de fin HC** : Heure de fin des heures creuses (ex: 07:00)
   - **Priorité heures creuses** : Pourcentage du temps de filtration à effectuer en HC (0-100%)
   - **Temps minimum de filtration** : Durée minimum en heures (défaut: 4h)
   - **Temps maximum de filtration** : Durée maximum en heures (défaut: 18h)

## Utilisation

### Entités créées

L'intégration crée les entités suivantes :

1. **Switch : Automatic Filtration**
   - Active/désactive la gestion automatique
   - Attributs :
     - `filtration_time_required` : Temps de filtration calculé
     - `water_temperature` : Température actuelle de l'eau
     - `schedule` : Planning de filtration
     - `off_peak_percentage` : % de temps en heures creuses

2. **Sensor : Required Filtration Time**
   - Affiche le temps de filtration requis en heures
   - Mis à jour toutes les 5 minutes

### Exemple d'automatisation

```yaml
# Notification si température trop élevée
automation:
  - alias: "Alerte température piscine élevée"
    trigger:
      - platform: numeric_state
        entity_id: sensor.pool_filtration_manager_required_filtration_time
        above: 15
    action:
      - service: notify.mobile_app
        data:
          message: "Attention : la piscine nécessite {{ states('sensor.pool_filtration_manager_required_filtration_time') }}h de filtration aujourd'hui !"

  # Activer la filtration automatique à 6h
  - alias: "Activer filtration auto le matin"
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
    name: Filtration automatique
  - entity: sensor.pool_filtration_manager_required_filtration_time
    name: Temps requis
  - type: attribute
    entity: switch.pool_filtration_manager_automatic_filtration
    attribute: schedule
    name: Planning
  - type: attribute
    entity: switch.pool_filtration_manager_automatic_filtration
    attribute: off_peak_percentage
    name: "% Heures creuses"
```

## Calcul du temps de filtration

Le temps de filtration est calculé selon la formule :
- **Base** : Température de l'eau / 2
- **Ajustement température extérieure** :
  - +20% si T° ext > 30°C
  - +10% si T° ext > 25°C
- **Limites** : Entre le minimum et maximum configurés (défaut 4-18h)

## Planification intelligente

L'intégration optimise le fonctionnement de la pompe :
- Privilégie les heures creuses selon le pourcentage configuré
- Répartit le reste du temps pendant la période la plus chaude (14h-18h par défaut)
- Contrôle automatiquement la pompe selon le planning calculé

## Contribution

Les contributions sont les bienvenues ! N'hésitez pas à :
- Signaler des bugs
- Proposer de nouvelles fonctionnalités
- Soumettre des pull requests

## Licence

MIT License

## Support

Pour toute question ou problème :
- Ouvrez une issue sur GitHub
- Consultez les discussions de la communauté Home Assistant
