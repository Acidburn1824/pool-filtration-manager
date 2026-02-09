# Guide d'installation et de configuration

## Installation

### Méthode 1 : Via HACS (Recommandé)

1. **Ajouter le repository personnalisé**
   - Ouvrez HACS dans votre Home Assistant
   - Cliquez sur "Integrations"
   - Cliquez sur le menu (⋮) en haut à droite
   - Sélectionnez "Custom repositories"
   - Ajoutez l'URL de votre repository GitHub
   - Catégorie : "Integration"
   - Cliquez sur "Add"

2. **Installer l'intégration**
   - Recherchez "Pool Filtration Manager" dans HACS
   - Cliquez sur "Download"
   - Redémarrez Home Assistant

### Méthode 2 : Installation manuelle

1. Copiez le dossier `pool_filtration_manager` dans :
   ```
   /config/custom_components/pool_filtration_manager/
   ```

2. Redémarrez Home Assistant

## Configuration initiale

### Prérequis

Avant de configurer l'intégration, assurez-vous d'avoir :

1. **Un capteur de température d'eau de piscine**
   - Exemple : `sensor.pool_water_temperature`
   - Doit retourner une valeur numérique en °C

2. **Un switch pour contrôler la pompe**
   - Exemple : `switch.pool_pump`
   - Peut être un Sonoff, Shelly, ou tout autre switch compatible

3. **Optionnel : Un capteur de température extérieure**
   - Exemple : `sensor.outdoor_temperature`
   - Permet d'affiner le calcul de filtration

### Étapes de configuration

1. **Ajouter l'intégration**
   - Allez dans `Configuration` → `Intégrations`
   - Cliquez sur `+ Ajouter une intégration`
   - Recherchez "Pool Filtration Manager"

2. **Remplir le formulaire**
   
   **Capteur de température de l'eau** (obligatoire)
   - Sélectionnez votre capteur de température d'eau
   
   **Capteur de température extérieure** (optionnel)
   - Sélectionnez votre capteur de température extérieure
   - Permet d'ajuster automatiquement le temps de filtration
   
   **Switch de la pompe** (obligatoire)
   - Sélectionnez le switch qui contrôle votre pompe
   
   **Heures creuses**
   - **Début** : Heure de début de vos heures creuses (ex: 02:00)
   - **Fin** : Heure de fin de vos heures creuses (ex: 07:00)
   
   **Priorité heures creuses** (0-100%)
   - Pourcentage du temps de filtration à effectuer en HC
   - Exemple : 80% = 80% du temps en HC, 20% en journée
   
   **Limites de filtration**
   - **Minimum** : Temps minimum même si température basse (défaut: 4h)
   - **Maximum** : Temps maximum même si température élevée (défaut: 18h)

3. **Validation**
   - Cliquez sur "Soumettre"
   - L'intégration créera automatiquement les entités

## Entités créées

### Switch : `switch.pool_filtration_manager_automatic_filtration`

**Description** : Active/désactive la gestion automatique de la filtration

**États** :
- `on` : Filtration automatique activée
- `off` : Filtration automatique désactivée

**Attributs** :
```yaml
filtration_time_required: "8.5h"  # Temps calculé nécessaire
water_temperature: 17              # Température actuelle de l'eau
schedule:                          # Planning calculé
  - "02:00-08:00"                  # Période en heures creuses
  - "14:00-16:30"                  # Période en journée
off_peak_percentage: 78.4          # % effectif en HC
```

### Sensor : `sensor.pool_filtration_manager_required_filtration_time`

**Description** : Temps de filtration requis en heures

**Unité** : heures (h)

**Attributs** :
```yaml
water_temperature: 17      # Température eau
outdoor_temperature: 22    # Température extérieure
```

## Exemples de configuration

### Configuration basique

```yaml
# Activation automatique le matin
automation:
  - alias: "Piscine - Activer filtration"
    trigger:
      - platform: time
        at: "06:00:00"
    action:
      - service: switch.turn_on
        target:
          entity_id: switch.pool_filtration_manager_automatic_filtration
```

### Configuration avec heures creuses Enedis

Pour la France métropolitaine, voici les plages HC courantes :

**Option Heures Creuses (8h)**
```yaml
off_peak_start: "22:30"
off_peak_end: "06:30"
priority_off_peak: 80
```

**Ou selon votre contrat**
```yaml
# Vérifiez vos horaires HC sur votre facture EDF
off_peak_start: "02:00"
off_peak_end: "07:00"
```

### Configuration avancée avec conditions

```yaml
automation:
  # Activer seulement en saison
  - alias: "Piscine - Gestion saisonnière"
    trigger:
      - platform: time
        at: "06:00:00"
    action:
      - choose:
          # Été : filtration auto
          - conditions:
              - condition: template
                value_template: "{{ now().month in [6, 7, 8, 9] }}"
            sequence:
              - service: switch.turn_on
                target:
                  entity_id: switch.pool_filtration_manager_automatic_filtration
          # Hiver : désactivé
          default:
            - service: switch.turn_off
              target:
                entity_id: switch.pool_filtration_manager_automatic_filtration
```

## Optimisation

### Ajustement du calcul de filtration

Le calcul par défaut utilise la formule : **Température / 2**

Vous pouvez personnaliser cela en modifiant `__init__.py` :

```python
def _calculate_filtration_time(self, water_temp: float | None, outdoor_temp: float | None) -> float:
    """Calculate required filtration time based on temperatures."""
    if water_temp is None:
        return 8.0
    
    # VOTRE FORMULE PERSONNALISÉE ICI
    # Exemple : Plus agressif pour eau chaude
    if water_temp > 28:
        base_time = water_temp / 1.8
    else:
        base_time = water_temp / 2
    
    # Ajustements...
    return max(4.0, min(18.0, base_time))
```

### Personnalisation des plages horaires

Par défaut, la filtration hors HC se fait de 14h à 18h (période la plus chaude).

Pour modifier, éditez `switch.py` :

```python
# Ligne ~270 environ
# Commencer à 14h pour période la plus chaude
start_dt = datetime.combine(now.date(), time(14, 0))

# Changez par exemple pour commencer à 12h
start_dt = datetime.combine(now.date(), time(12, 0))
```

## Dépannage

### La pompe ne démarre pas

1. Vérifiez que le switch automatique est `on`
2. Vérifiez les logs : `Configuration` → `Logs`
3. Vérifiez que l'heure actuelle correspond au planning
4. Vérifiez que le switch de la pompe fonctionne manuellement

### Le temps de filtration semble incorrect

1. Vérifiez la température de l'eau dans les attributs
2. Vérifiez les limites min/max configurées
3. Consultez les logs pour voir le calcul effectué

### Les heures creuses ne sont pas respectées

1. Vérifiez vos horaires HC dans la configuration
2. Vérifiez l'attribut `schedule` du switch
3. Vérifiez que le pourcentage HC est correct

### Commandes de debug

```bash
# Voir les logs en temps réel
tail -f /config/home-assistant.log | grep pool_filtration

# Vérifier les entités créées
ha core state
```

## Support

Pour toute question :
- Ouvrez une issue sur GitHub
- Consultez les discussions de la communauté
- Vérifiez les logs Home Assistant

## Mise à jour

### Via HACS
1. Ouvrez HACS
2. Recherchez "Pool Filtration Manager"
3. Cliquez sur "Update" si disponible
4. Redémarrez Home Assistant

### Manuellement
1. Remplacez les fichiers dans `custom_components/pool_filtration_manager/`
2. Redémarrez Home Assistant
