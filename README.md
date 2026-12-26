# Portfolio-msaddouki

Portfolio DevOps / MLOps de Mohamed SADDOUKI : parcours, projets et compétences.

Adresse prévue : <https://msaddouki.github.io/Portfolio-msaddouki/>

## Contenu

| Chemin | Rôle |
| --- | --- |
| `site/index.html` | Textes et illustration (SVG intégré) |
| `site/style.css` | Mise en page, couleurs, thèmes clair et sombre |
| `site/assets/` | Police Archivo (licence OFL), favicon, image de partage |
| `tools/check_links.py` | Contrôle des fichiers et des ancres référencés |
| `.github/workflows/pages.yml` | Contrôles à chaque push, déploiement depuis `main` |

Le site est statique : ni JavaScript, ni dépendance à installer, ni ressource
chargée depuis un autre domaine.

## Voir le site en local

```bash
python3 -m http.server -d site 8000   # http://localhost:8000
```

## Déploiement

1. Une seule fois : **Settings > Pages > Source : GitHub Actions**.
2. Chaque push sur `main` passe les contrôles puis déploie le dossier `site/`.
   Le commit déployé s'affiche en pied de page.
