# Web scraping de resultados de la Copa Mundial de la FIFA

![Python](https://img.shields.io/badge/Python-3.12-3776AB?logo=python&logoColor=white)
![Selenium](https://img.shields.io/badge/Selenium-4-43B02A?logo=selenium&logoColor=white)

Automatiza un navegador con Selenium para extraer los partidos (local, marcador y visitante) de la página de Wikipedia de una Copa Mundial y los guarda en CSV. El proyecto nació con la edición de 1982 y hoy acepta cualquier año.

## Qué demuestra

- Navegación automatizada con Selenium 4 en modo headless.
- Localización de elementos con XPath sobre tablas HTML.
- Gestión automática del driver de Chrome (Selenium Manager), sin rutas fijas.
- Salida tabular lista para análisis.

## Estructura

```
.
├── src/worldcup_scraper.py      # scraper parametrizable por año
├── First_web_scrapping.ipynb    # versión exploratoria original
└── requirements.txt
```

## Uso

Requiere Google Chrome instalado.

```bash
pip install -r requirements.txt
python src/worldcup_scraper.py --year 1982
python src/worldcup_scraper.py --year 2022 --show-browser
```

## Salida

`worldcup_1982.csv`

| home | score | away | year |
|---|---|---|---|
| Equipo local | Marcador | Equipo visitante | 1982 |

## Próximos pasos

- Recorrer varias ediciones y consolidar un histórico.
- Separar goles locales y visitantes en columnas numéricas para análisis.
