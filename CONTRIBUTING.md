# Contribution Guidelines

Merci de votre intérêt pour contribuer à Pool Filtration Manager ! 🌊

## Comment contribuer

### Signaler un bug

1. Vérifiez que le bug n'a pas déjà été signalé dans les [Issues](../../issues)
2. Créez une nouvelle issue en utilisant le template "Bug Report"
3. Incluez :
   - Version de Home Assistant
   - Version de l'intégration
   - Logs pertinents
   - Configuration (en masquant les données sensibles)
   - Étapes pour reproduire le problème

### Proposer une fonctionnalité

1. Vérifiez que la fonctionnalité n'a pas déjà été proposée
2. Créez une issue avec le template "Feature Request"
3. Décrivez clairement :
   - Le besoin
   - La solution proposée
   - Les alternatives considérées

### Soumettre du code

1. **Forkez le repository**

2. **Créez une branche**
   ```bash
   git checkout -b feature/ma-nouvelle-fonctionnalite
   ```

3. **Suivez les conventions de code**
   - Utilisez Black pour le formatage Python
   - Respectez PEP 8
   - Ajoutez des docstrings aux fonctions
   - Commentez le code complexe

4. **Testez vos modifications**
   - Testez sur une instance Home Assistant de développement
   - Vérifiez que l'intégration démarre sans erreur
   - Testez les cas limites

5. **Commitez vos changements**
   ```bash
   git commit -m "feat: ajout de la fonctionnalité X"
   ```
   
   Utilisez les préfixes de commit conventionnels :
   - `feat:` nouvelle fonctionnalité
   - `fix:` correction de bug
   - `docs:` documentation
   - `style:` formatage
   - `refactor:` refactoring
   - `test:` tests
   - `chore:` maintenance

6. **Pushez vers votre fork**
   ```bash
   git push origin feature/ma-nouvelle-fonctionnalite
   ```

7. **Créez une Pull Request**
   - Décrivez clairement les changements
   - Référencez les issues liées
   - Ajoutez des captures d'écran si pertinent

## Structure du code

```
pool_filtration_manager/
├── __init__.py          # Point d'entrée, coordinateur
├── config_flow.py       # Configuration UI
├── const.py             # Constantes
├── switch.py            # Entité switch principale
├── sensor.py            # Entités capteurs
├── manifest.json        # Métadonnées de l'intégration
├── strings.json         # Traductions par défaut
└── translations/
    └── fr.json          # Traductions françaises
```

## Conventions de code

### Python

```python
"""Module docstring."""
from __future__ import annotations

import logging

_LOGGER = logging.getLogger(__name__)


class MyClass:
    """Class docstring."""

    def my_method(self, param: str) -> bool:
        """Method docstring.
        
        Args:
            param: Description du paramètre
            
        Returns:
            Description de la valeur retournée
        """
        return True
```

### Nommage

- Classes : `PascalCase`
- Fonctions/méthodes : `snake_case`
- Constantes : `UPPER_SNAKE_CASE`
- Variables privées : `_leading_underscore`

### Logging

```python
_LOGGER.debug("Message de debug détaillé")
_LOGGER.info("Information importante")
_LOGGER.warning("Avertissement")
_LOGGER.error("Erreur : %s", error)
```

## Tests

Pour tester l'intégration :

1. **Installation dans Home Assistant de dev**
   ```bash
   # Copiez dans votre instance de développement
   cp -r pool_filtration_manager /config/custom_components/
   ```

2. **Vérification des logs**
   ```bash
   tail -f /config/home-assistant.log | grep pool_filtration
   ```

3. **Tests manuels**
   - Ajout/suppression de l'intégration
   - Modification de la configuration
   - Activation/désactivation du switch
   - Vérification du planning généré

## Documentation

Toute nouvelle fonctionnalité doit être documentée :

- Mettez à jour le README.md
- Ajoutez des exemples dans AUTOMATIONS.md
- Mettez à jour INSTALLATION.md si nécessaire
- Ajoutez les traductions dans strings.json et translations/

## Questions ?

N'hésitez pas à :
- Ouvrir une issue de type "Question"
- Participer aux discussions existantes
- Consulter la [documentation Home Assistant](https://developers.home-assistant.io/)

## Code de conduite

- Soyez respectueux et constructif
- Accueillez les nouveaux contributeurs
- Concentrez-vous sur le problème, pas sur la personne
- Acceptez les critiques constructives

Merci pour votre contribution ! 🙏
