# HANDOFF · TP Clase 10: ¿conviene visitar a los que nadie visita?

Documento vivo para retomar el trabajo entre sesiones.

- **Al empezar una sesión:** leerlo antes de hacer cualquier otra cosa.
- **Al terminar:** actualizar estados, resultados, pendientes y dudas. El historial de decisiones (sección 3) y el de sesiones no se borran: si una decisión cambia, se agrega otra que la reemplaza.

**Última actualización:** lunes 07/12/2026.

## 1 · Objetivo y entrega

**Entrega: viernes 18/12/2026, por grupo.** El sábado 12/12 se trabaja en grupo, en clase.

El laboratorio A quiere contratar 5 representantes para visitar a 1000 ginecólogos y obstetras que hoy no están en ninguna lista (no aparecen en el corte C). Hay 2.955 candidatos sobre 5.828.

Preguntas:
1. ¿Cuántas recetas más por año ganaría el laboratorio?
2. ¿A qué 1000 ginecólogos tendría que visitar?

Se entrega **un notebook** (Python o R) con el razonamiento y las 4 partes de la sección 2.

Referencias: [guia_ejercicio.pdf](guia_ejercicio.pdf), [LEEME.md](LEEME.md), [notebooks/](notebooks/). Los datos no se comparten fuera del curso.

**Datos** (`notebooks/datos/`):
- Recetas por médico, mes y marca, meses 1 a 32.
- Listas de visita en tres fotos: corte A (mes 8), B (mes 24) y C (mes 32).
- El archivo registra entre 20 y 25 de cada 100 recetas del mercado (mercado ≈ archivo × 4 a 5).

## 2 · Estado de las 4 partes exigidas

Estados posibles: pendiente, en curso, lista. Todavía no existe el notebook de entrega.

| Parte | Estado |
|---|---|
| 1. Grafo causal | **Pendiente** |
| 2. Estimación y los 1000 médicos | **Pendiente** |
| 3. Pruebas de validación | **Pendiente** |
| 4. Supuestos | **Pendiente** |

### 2.1 · Grafo causal: pendiente
Tiene que mostrar qué hace que un médico reciba la visita y qué hace que recete una marca.

### 2.2 · Estimación: pendiente
| Dato | Valor |
|---|---|
| Recetas ganadas por año | (sin calcular) |
| Intervalo | (sin calcular) |
| Meses usados | (sin definir) |
| Archivo o mercado | (sin definir) |
| Lista de 1000 médicos | (sin armar) |

### 2.3 · Pruebas de validación: pendiente
| Prueba | Resultado |
|---|---|
| Visita falsa | (sin correr) |
| Marcas de A no promocionadas | (sin correr) |
| Otras (curvas previas mes a mes, dejar de visitar) | (sin correr) |

### 2.4 · Supuestos: pendiente
Hay que decir cuáles se pueden revisar con los datos. Punto de partida, tomado del paso 25 (todavía sin discutir ni revisar en los datos reales):

| Supuesto | ¿Se puede revisar? |
|---|---|
| Grupos comparables y tendencias paralelas | En parte: meses previos y visita falsa |
| El efecto en los 1000 nuevos es como el de los que entraron a una lista | En parte: mirar el efecto por volumen |
| El volumen de cada médico no cambia | En parte: estabilidad en meses anteriores |
| El efecto llega pronto y dura | En parte: curvas (no se sabe el mes de entrada) |
| Los representantes nuevos visitan como los actuales | No |
| Lo que ganan las promocionadas no lo pierden otras marcas de A | Sí: no promocionadas y total de A |

## 3 · Decisiones tomadas

No se borran.

| Fecha | Decisión | Motivo |
|---|---|---|
| 07/12/2026 | Usar este `HANDOFF.md`, en la carpeta del TP, como registro entre sesiones | Retomar el trabajo sin perder contexto |

Sobre el análisis todavía no se decidió nada (método, grupos, períodos ni métrica).

## 4 · Resultados numéricos

### Del TP
Ninguno todavía.

### Descriptivos de la cátedra
Salidas guardadas en [26_los_datos_reales.ipynb](notebooks/26_los_datos_reales.ipynb). No son estimaciones del efecto.

- Ginecólogos y obstetras: 5.828. Sin visita en el corte C: 2.955.
- Historias de visita (A B C; 1 = en alguna lista):

| 000 | 001 | 010 | 011 | 100 | 101 | 110 | 111 |
|---|---|---|---|---|---|---|---|
| 2.626 | 171 | 33 | 350 | 204 | 182 | 92 | 2.170 |

- Por categoría de volumen (meses 1 a 8; 1 = los que más recetan):

| Categoría | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| Recetas por mes (archivo) | 31,81 | 7,80 | 2,08 | 0,34 | 0,02 |
| En lista, corte A | 81 % | 64 % | 43 % | 25 % | 14 % |
| En lista, corte C | 85 % | 67 % | 45 % | 27 % | 23 % |

Comprobado el 07/12: `recetas.csv` tiene 1.108.172 filas y 1.920.123 recetas, como dice la guía.

### Mundo de juguete (pasos 21 a 25)
Es simulado: sirve para validar el método, **no va como resultado del TP**. El efecto verdadero es +5 puntos de share.

| Cuenta | Resultado | Notebook |
|---|---|---|
| Visitados contra no visitados | +7,5 | 21 |
| Diferencia en diferencias simple | +8,6 | 22 |
| Visita falsa, sin fijar nada | +0,82 (falla) | 23 |
| Diferencia en diferencias entre comparables (matrícula × categoría) | +5,0 (4,8 a 5,3) | 24 |
| Visita falsa entre comparables | +0,17 (−0,17 a 0,52) | 24 |

## 5 · Pendientes y próximos pasos

En orden (propuesta, a confirmar con el grupo):

1. **Arreglar la lectura de datos.** Los notebooks y la guía piden `datos/recetas.csv.gz`, pero en la carpeta está `recetas.csv` (descomprimido). El paso 26 tiene guardado un `FileNotFoundError` por esto.
2. Crear el notebook de entrega y armar la tabla con una fila por médico (código de la parte 4 de la guía).
3. Dibujar el grafo causal.
4. Definir grupos tratado y control, períodos antes y después, y qué hacer con las 8 historias de visita.
5. Ver las curvas mes a mes y correr la visita falsa **antes** de dar por buena una estimación.
6. Estimar el efecto entre comparables (volumen, matrícula, `recetaba_antes`), con intervalo.
7. Correr las demás pruebas (no promocionadas y otras).
8. Elegir los 1000 médicos y pasar de puntos de share a recetas por año.
9. Escribir los supuestos y las conclusiones.
10. Revisar que el notebook corra de principio a fin y entregar (18/12).

Meta sugerida: llegar al sábado 12/12 con los pasos 1 a 5 hechos.

Entorno: hay un `.venv` en la carpeta del TP con `numpy`, `pandas` y `matplotlib`.

## 6 · Dudas abiertas (docente o grupo)

1. «Recetas ganadas por el laboratorio»: ¿alcanza con las promocionadas o hay que descontar lo que pierdan las otras marcas de A? Propuesta: informar el total de A y las promocionadas por separado.
2. ¿Informar en recetas del archivo, del mercado o ambas? Si es mercado, ¿cómo incorporar el factor 4 a 5 en el intervalo?
3. Las historias mixtas (001, 010, 100, 101, 110): ¿se usan o se excluyen? En 001 la entrada fue entre los meses 25 y 32, así que queda poco «después».
4. Los candidatos sin visita parecen ser sobre todo de poco volumen. ¿Hasta dónde vale trasladarles el efecto medido en los que sí entraron a una lista?
5. Muchos médicos tienen meses sin recetas: ¿cómo tratar a los que no tienen ninguna en el período antes o después?
6. ¿Qué año base usar para el volumen futuro? (candidato: meses 21 a 32)

## Historial de sesiones

- **07/12/2026:** se creó este documento a partir de la guía, el LEEME y los notebooks 21 a 26. No se hizo análisis ni se modificaron notebooks ni datos.
