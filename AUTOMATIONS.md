# Exemples d'automatisations avancées pour Pool Filtration Manager

## Automatisations complètes

### 1. Gestion automatique avec détection de présence

```yaml
# Activation automatique selon la saison
automation:
  - alias: "Piscine - Activer filtration (saison)"
    trigger:
      - platform: time
        at: "06:00:00"
    condition:
      - condition: template
        value_template: "{{ now().month in [5, 6, 7, 8, 9] }}"  # Mai à Septembre
    action:
      - service: switch.turn_on
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration

  - alias: "Piscine - Désactiver filtration (hors saison)"
    trigger:
      - platform: time
        at: "22:00:00"
    condition:
      - condition: template
        value_template: "{{ now().month not in [5, 6, 7, 8, 9] }}"
    action:
      - service: switch.turn_off
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration
```

### 2. Notifications intelligentes

```yaml
automation:
  # Alerte température élevée
  - alias: "Piscine - Alerte température élevée"
    trigger:
      - platform: numeric_state
        entity_id: sensor.pool_filtration_manager_required_filtration_time
        above: 12
    action:
      - service: notify.mobile_app
        data:
          title: "⚠️ Filtration piscine"
          message: >
            La température nécessite {{ states('sensor.pool_filtration_manager_required_filtration_time') }}h 
            de filtration. Température eau: {{ state_attr('switch.pool_filtration_manager_automatic_filtration', 'water_temperature') }}°C
          data:
            importance: high
            channel: Piscine
            notification_icon: mdi:pool

  # Rapport quotidien
  - alias: "Piscine - Rapport quotidien"
    trigger:
      - platform: time
        at: "08:00:00"
    condition:
      - condition: state
        entity_id: switch.pool_filtration_manager_automatic_filtration
        state: "on"
    action:
      - service: notify.mobile_app
        data:
          title: "📊 Rapport piscine du jour"
          message: >
            🌡️ Température: {{ state_attr('switch.pool_filtration_manager_automatic_filtration', 'water_temperature') }}°C
            ⏱️ Filtration prévue: {{ states('sensor.pool_filtration_manager_required_filtration_time') }}h
            ⚡ En heures creuses: {{ state_attr('switch.pool_filtration_manager_automatic_filtration', 'off_peak_percentage') }}%
            📅 Planning: {{ state_attr('switch.pool_filtration_manager_automatic_filtration', 'schedule') }}
```

### 3. Extension avec traitement automatique

```yaml
automation:
  # Injection chlore après forte utilisation
  - alias: "Piscine - Traitement après baignade"
    trigger:
      - platform: state
        entity_id: binary_sensor.pool_usage
        to: "off"
        for:
          hours: 2
    condition:
      - condition: state
        entity_id: switch.pool_filtration_manager_automatic_filtration
        state: "on"
    action:
      # Forcer filtration pendant 30min
      - service: switch.turn_on
        target:
          entity_id: switch.pool_pump
      - delay:
          minutes: 30
      # Injection produit
      - service: switch.turn_on
        target:
          entity_id: switch.chlorine_dispenser
      - delay:
          minutes: 5
      - service: switch.turn_off
        target:
          entity_id: switch.chlorine_dispenser
      # Notification
      - service: notify.mobile_app
        data:
          message: "Traitement automatique de la piscine effectué"

  # Régulation pH automatique
  - alias: "Piscine - Alerte pH"
    trigger:
      - platform: numeric_state
        entity_id: sensor.pool_ph
        below: 7.0
      - platform: numeric_state
        entity_id: sensor.pool_ph
        above: 7.6
    action:
      - service: notify.mobile_app
        data:
          title: "⚠️ pH piscine"
          message: >
            Le pH est à {{ states('sensor.pool_ph') }}.
            {% if states('sensor.pool_ph')|float < 7.0 %}
            Ajoutez du pH+
            {% else %}
            Ajoutez du pH-
            {% endif %}
          data:
            importance: high
```

### 4. Optimisation énergétique avancée

```yaml
automation:
  # Ajustement dynamique heures creuses
  - alias: "Piscine - Optimisation HC dynamique"
    trigger:
      - platform: time_pattern
        hours: "/1"  # Vérification toutes les heures
    condition:
      - condition: state
        entity_id: switch.pool_filtration_manager_automatic_filtration
        state: "on"
    action:
      - choose:
          # Si journée très chaude prévue, augmenter filtration HC
          - conditions:
              - condition: numeric_state
                entity_id: sensor.weather_forecast_temperature_max
                above: 35
            sequence:
              - service: notify.mobile_app
                data:
                  message: "Journée très chaude prévue - Augmentation de la filtration recommandée"
          
          # Si pluie prévue, on peut réduire légèrement
          - conditions:
              - condition: state
                entity_id: weather.home
                state: "rainy"
            sequence:
              - service: logbook.log
                data:
                  name: "Pool Manager"
                  message: "Pluie détectée - filtration standard maintenue"

  # Mode économie d'énergie
  - alias: "Piscine - Mode éco si absence"
    trigger:
      - platform: state
        entity_id: binary_sensor.family_home
        to: "off"
        for:
          hours: 24
    condition:
      - condition: state
        entity_id: switch.pool_filtration_manager_automatic_filtration
        state: "on"
    action:
      - service: notify.mobile_app
        data:
          title: "Mode éco piscine activé"
          message: "Absence détectée - La filtration s'adapte au minimum nécessaire"
```

### 5. Dashboard complet

```yaml
# Carte graphique complète
type: vertical-stack
cards:
  - type: entity
    entity: switch.pool_filtration_manager_automatic_filtration
    name: Gestion automatique

  - type: sensor
    entity: sensor.pool_filtration_manager_required_filtration_time
    graph: line
    hours_to_show: 168
    name: Temps de filtration (7j)

  - type: entities
    title: Informations actuelles
    entities:
      - entity: sensor.pool_temperature
        name: "🌡️ Température eau"
      - type: attribute
        entity: switch.pool_filtration_manager_automatic_filtration
        attribute: filtration_time_required
        name: "⏱️ Filtration requise"
      - type: attribute
        entity: switch.pool_filtration_manager_automatic_filtration
        attribute: off_peak_percentage
        name: "⚡ % Heures creuses"
      - entity: switch.pool_pump
        name: "🔄 Pompe"

  - type: markdown
    title: Planning du jour
    content: >
      {% set schedule = state_attr('switch.pool_filtration_manager_automatic_filtration', 'schedule') %}
      {% if schedule %}
      **Périodes de filtration :**
      {% for period in schedule %}
      - {{ period }}
      {% endfor %}
      {% else %}
      Aucun planning actif
      {% endif %}

  - type: gauge
    entity: sensor.pool_temperature
    min: 10
    max: 35
    severity:
      green: 20
      yellow: 26
      red: 30
    name: Température eau

  - type: history-graph
    title: Historique 24h
    hours_to_show: 24
    entities:
      - entity: sensor.pool_temperature
      - entity: switch.pool_pump
      - entity: sensor.pool_filtration_manager_required_filtration_time
```

## Scripts utiles

```yaml
script:
  # Nettoyage manuel avec filtration forcée
  pool_cleaning_mode:
    alias: "Piscine - Mode nettoyage"
    sequence:
      - service: switch.turn_off
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration
      - service: switch.turn_on
        target:
          entity_id: switch.pool_pump
      - service: notify.mobile_app
        data:
          message: "Mode nettoyage activé - La pompe fonctionnera en continu"
      - delay:
          hours: 2
      - service: switch.turn_on
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration
      - service: notify.mobile_app
        data:
          message: "Mode nettoyage terminé - Retour au mode automatique"

  # Hivernage
  pool_winterize:
    alias: "Piscine - Hivernage"
    sequence:
      - service: switch.turn_off
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration
      - service: switch.turn_off
        target:
          entity_id: switch.pool_pump
      - service: notify.mobile_app
        data:
          title: "❄️ Hivernage piscine"
          message: "La filtration automatique est désactivée pour l'hiver"
```
