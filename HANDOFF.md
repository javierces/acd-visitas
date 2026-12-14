# HANDOFF · TP Clase 10: ¿conviene visitar a los que nadie visita?

Documento vivo para retomar el trabajo entre sesiones.

- **Al empezar una sesión:** leerlo antes de hacer cualquier otra cosa.
- **Al terminar:** actualizar estados, resultados, pendientes y dudas. El historial de decisiones (sección 3) y el de sesiones no se borran: si una decisión cambia, se agrega otra que la reemplaza.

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

Estados posibles: pendiente, en curso, lista. El notebook de entrega es [entrega.ipynb](notebooks/entrega.ipynb): tiene 6 bloques de código (datos, grupos, tabla antes/después, curvas, DiD simple y visita falsa, DiD entre comparables) y corre de principio a fin. Todavía no tiene texto: el razonamiento está sólo en los comentarios del código.

| Parte | Estado |
|---|---|
| 1. Grafo causal | **Pendiente** |
| 2. Estimación y los 1000 médicos | **En curso**: hay un efecto provisorio en puntos de share; faltan las recetas por año y la lista |
| 3. Pruebas de validación | **En curso**: hay dos corridas y una no pasa |
| 4. Supuestos | **Pendiente** |

### 2.1 · Grafo causal: pendiente
Tiene que mostrar qué hace que un médico reciba la visita y qué hace que recete una marca.

### 2.2 · Estimación: en curso
| Dato | Valor |
|---|---|
| Efecto entre comparables (provisorio) | +7,85 puntos de share (IC 95 %: 3,97 a 10,90) |
| Recetas ganadas por año | (sin calcular) |
| Intervalo de las recetas por año | (sin calcular) |
| Meses usados | Antes: 1 a 8. Después: 24 a 32. Se descartan 9 a 23. Año base para el volumen: (sin definir) |
| Archivo o mercado | (sin definir) |
| Lista de 1000 médicos | (sin armar) |

### 2.3 · Pruebas de validación: en curso
Resultados entre comparables. Las dos primeras deberían dar cerca de 0.

| Prueba | Resultado |
|---|---|
| Visita falsa (meses 1 a 4 contra 5 a 8) | +1,44 (−0,11 a 2,76): pasa por muy poco |
| Marcas de A no promocionadas | +2,56 (0,65 a 4,41): **no pasa** |
| Curvas previas mes a mes (sin fijar nada) | Señal de alerta: la diferencia entre «empezó» y «nunca» ya subía antes de las visitas (de 0,72 en el mes 1 a 3,58 en el mes 8) |
| Dejar de visitar (grupo «dejó») | (sin correr) |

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

Decisiones de análisis que ya usa `entrega.ipynb`. Son provisorias: falta confirmarlas con el grupo.

| Decisión | Motivo |
|---|---|
| Método: diferencia en diferencias del share de las promocionadas | Es el de los notebooks 22 a 24 |
| Tratado: «empezó» (011). Control: «nunca» (000) | «Empezó» es lo más parecido al plan: no recibía visitas y pasó a recibirlas |
| No usar por ahora las historias 001, 010, 101 y 110 | No dan un antes y un después claros |
| Antes: meses 1 a 8. Después: meses 24 a 32 | Entre 9 y 23 no se sabe en qué mes entró cada médico |
| Conservar con 0 a los médicos sin recetas en un período | No perderlos de la tabla |
| Comparar dentro de matrícula × categoría de volumen | Que los grupos sean de médicos parecidos |
| Pesar los casilleros por las recetas de «empezó», no por cantidad de médicos (como hace el notebook 24) | Muchos casi no recetan y su share es ruido |

## 4 · Resultados numéricos

### Del TP
Todos de [entrega.ipynb](notebooks/entrega.ipynb), en puntos de share. Intervalos del 95 % sorteando médicos 300 veces.

| Cuenta | Resultado | Bloque |
|---|---|---|
| DiD simple | +4,23 (1,59 a 7,40) | 5 |
| Visita falsa, sin fijar nada | +1,19 (0,00 a 2,42) | 5 |
| DiD entre comparables | +7,85 (3,97 a 10,90) | 6 |
| Visita falsa entre comparables | +1,44 (−0,11 a 2,76) | 6 |
| No promocionadas entre comparables | +2,56 (0,65 a 4,41) | 6 |

**Cómo leerlo:** el +7,85 es provisorio. Las pruebas sugieren que una parte puede no deberse a la visita.

Médicos por grupo: nunca 2.626, siempre 2.170, empezó 350, dejó 204, otro 478. Sin recetas en el «antes»: 96 de «empezó» y 701 de «nunca». En el «después»: 26 y 986.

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

1. ~~**Arreglar la lectura de datos.**~~ **Hecho (commits 6789830 y 5dca889):** ahora está `datos/recetas.csv.gz` y los notebooks se volvieron a ejecutar.
2. ~~Crear el notebook de entrega y armar la tabla con una fila por médico.~~ **Hecho** (bloques 1 a 3).
3. ~~Definir grupos y períodos, ver las curvas y correr la visita falsa.~~ **Hecho** (bloques 2 a 5); falta confirmar las decisiones con el grupo.
4. ~~Primera estimación entre comparables, con intervalo.~~ **Hecho** (bloque 6), provisoria.
5. **Entender por qué no pasa la prueba de las no promocionadas** y por qué el efecto sube de +4,23 a +7,85 entre comparables. Para probar: sumar `recetaba_antes` a los casilleros, pesar por cantidad de médicos y ver qué casilleros empujan el resultado.
6. Revisar la categoría en la visita falsa: se calcula con los meses 1 a 8, que incluyen su propio «después» (5 a 8).
7. Correr la prueba con los que dejaron de recibir visitas.
8. Dibujar el grafo causal.
9. Elegir los 1000 médicos y pasar de puntos de share a recetas por año, con intervalo.
10. Escribir los supuestos, las conclusiones y el texto del notebook.
11. Revisar que el notebook corra de principio a fin y entregar.

Entorno: hay un `.venv` en la carpeta del TP con `numpy`, `pandas` y `matplotlib`.

## 6 · Dudas abiertas

1. «Recetas ganadas por el laboratorio»: ¿alcanza con las promocionadas o hay que descontar lo que pierdan las otras marcas de A? Propuesta: informar el total de A y las promocionadas por separado.
2. ¿Informar en recetas del archivo, del mercado o ambas? Si es mercado, ¿cómo incorporar el factor 4 a 5 en el intervalo?
3. Las historias mixtas (001, 010, 100, 101, 110): ¿se usan o se excluyen? Por ahora no entran en la estimación. En 001 la entrada fue entre los meses 25 y 32, así que queda poco «después».
4. Los candidatos sin visita parecen ser sobre todo de poco volumen. ¿Hasta dónde vale trasladarles el efecto medido en los que sí entraron a una lista?
5. Muchos médicos tienen meses sin recetas: ¿cómo tratar a los que no tienen ninguna en el período antes o después? Por ahora quedan con 0.
6. ¿Qué año base usar para el volumen futuro? (candidato: meses 21 a 32)
7. Si la prueba de las no promocionadas sigue sin pasar, ¿cómo se informa el efecto: se corrige, se da un rango o se presenta como un máximo?

## Historial de sesiones

- se creó este documento a partir de la guía, el LEEME y los notebooks 21 a 26. No se hizo análisis ni se modificaron notebooks ni datos.
- se repasó la consigna (guía + notebooks 21 a 26) para explicarla. Se marcó como resuelto el pendiente 1 (lectura de `recetas.csv.gz`). No se hizo análisis.
- se actualizó este documento con lo hecho en `entrega.ipynb` (bloques 1 a 6): decisiones provisorias, primeros resultados y pruebas. Se volvió a ejecutar el código y dio los mismos números. No se modificaron notebooks ni datos.
