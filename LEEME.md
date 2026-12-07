# Clase 10 · ¿Conviene visitar a los que nadie visita?

Un problema real de una empresa. Los pasos 21 a 25 trabajan en un mundo de juguete simulado, con la misma forma que
los datos reales, donde se conoce la respuesta. El paso 26 muestra los datos reales y plantea el ejercicio.

**Entrega del ejercicio: viernes 18 de diciembre de 2026, por grupo.** El sábado 12, en clase, se trabaja por grupo.

| Archivo | Qué hay |
|---|---|
| `guia_ejercicio.pdf` | El negocio, el ejercicio y los archivos, columna por columna, con código para leerlos y unirlos |
| `notebooks/21_el_mundo_de_las_visitas.ipynb` | Paso 21 · El mundo de las visitas |
| `notebooks/22_los_grupos_y_las_curvas.ipynb` | Paso 22 · Los grupos y las curvas |
| `notebooks/23_la_visita_falsa.ipynb` | Paso 23 · La visita falsa |
| `notebooks/24_grupos_comparables.ipynb` | Paso 24 · Grupos comparables |
| `notebooks/25_de_puntos_a_recetas.ipynb` | Paso 25 · De puntos de share a recetas por año |
| `notebooks/26_los_datos_reales.ipynb` | Paso 26 · Los datos reales |
| `notebooks/dibujo.py` | Las funciones de dibujo que usan los notebooks |
| `notebooks/visitas.py` | La máquina del mundo de juguete y las cuentas que comparten los pasos 22 a 25 |
| `notebooks/datos/` | Los cuatro archivos reales: `medicos.csv`, `recetas.csv.gz`, `marcas.csv`, `visitas.csv` |

## Cómo correrlos

- `dibujo.py`, `visitas.py` y la carpeta `datos/` tienen que estar en la misma carpeta que los notebooks. Usen el
  `dibujo.py` de este zip: tiene funciones que el de la clase 9 no tiene.
- Alcanza con `pip install numpy pandas matplotlib jupyter`.
- **En Google Colab:** subir también `dibujo.py`, `visitas.py` y, dentro de una carpeta `datos`, los cuatro archivos.
- Cada notebook tarda menos de un minuto.

Los notebooks ya traen las salidas: se pueden leer sin correrlos.

## Sobre los datos

Son recetas reales de anticonceptivos hormonales de médicos de AMBA ampliado, durante 32 meses, y las listas de visita
de un laboratorio. Médicos, representantes, laboratorios y marcas tienen códigos inventados. Son para este ejercicio:
no los compartan fuera del curso.
