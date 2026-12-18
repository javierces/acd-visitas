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

Estados posibles: pendiente, en curso, lista. El notebook de entrega es [entrega.ipynb](notebooks/entrega.ipynb): tiene 9 bloques de código (datos, grupos, tabla antes/después, curvas, DiD simple y visita falsa, DiD entre comparables con triple diferencia y total de A, regresión a la media, lista y recetas por año, revisiones por marca y por categoría) y corre de principio a fin en unos 35 segundos. Desde el 18/12 ya incluye las decisiones de las dudas 1 a 7. Desde el 18/12 tiene el texto completo (33 celdas: 11 de código y 22 de texto): la respuesta corta, una sección por parte, el resumen de pruebas, la tabla de supuestos y la conclusión para la gerencia. **Falta completar el nombre del grupo** en la primera celda.

| Parte | Estado |
|---|---|
| 1. Grafo causal | **Lista** (sección 1 del notebook) |
| 2. Estimación y los 1000 médicos | **Lista** (secciones 5 a 7) |
| 3. Pruebas de validación | **Lista** (secciones 4, 5, 8, 9 y 10) |
| 4. Supuestos | **Lista** (sección 11) |

### 2.1 · Grafo causal: hecho
Es el del paso 21 adaptado a los datos reales, en dos versiones: la situación actual y el plan, como intervención (paso 25).
- **Fijadas:** matrícula y volumen (casilleros). También «sigue recetando», porque sólo entran médicos activos.
- **Ocultas:** la afinidad por A (no cambia: la DiD la resta) y la tendencia propia del médico (cambia: la miran las pruebas).
- Matrícula y volumen apuntan a la visita y a la tendencia; por eso se fijan.
- La flecha visita → no promocionadas va punteada en rojo: es el arrastre, que no sabemos cuánto pesa.

### 2.2 · Estimación: en curso
| Dato | Valor |
|---|---|
| Efecto (rango, decisiones de las dudas 5 y 7) | De +4,44 (triple diferencia) a +6,24 (DiD entre comparables); central ≈ +5,34; intervalo amplio de 1,57 a 8,72. Sólo médicos con recetas en los dos períodos |
| Recetas ganadas por año | Archivo: 3.680 a 5.173 (central 4.427). Mercado: 14.719 (piso × 4) a 25.867 (techo × 5) |
| Intervalo de las recetas por año | Archivo: 1.297 a 7.228. Mercado: 5.188 a 36.142 |
| Meses usados | Antes: 1 a 8. Después: 24 a 32. Se descartan 9 a 23. Volumen: meses 21 a 32, menos 7 % por regresión a la media |
| Archivo o mercado | Cuentas en el archivo; respuesta final también en el mercado (piso × 4, techo × 5) |
| Lista de 1000 médicos | Bloque 8: los 1000 candidatos que más recetan en los meses 21 a 32 (89.103 recetas del archivo por año). 813 son 000, 108 son 100, 60 son 110 y 19 son 010 |

### 2.3 · Pruebas de validación: en curso
Resultados entre comparables. Las dos primeras deberían dar cerca de 0.

| Prueba | Resultado |
|---|---|
| Visita falsa (meses 1 a 4 contra 5 a 8) | +1,44 (−0,11 a 2,76): pasa por muy poco |
| Marcas de A no promocionadas | +2,56 (0,65 a 4,41): **no pasa** |
| Curvas previas mes a mes (sin fijar nada) | Señal de alerta: la diferencia entre «empezó» y «nunca» ya subía antes de las visitas (de 0,72 en el mes 1 a 3,58 en el mes 8) |
| Dejar de visitar («dejó» contra «siempre», entre comparables, médicos activos) | Promocionadas −3,28 (−6,56 a −0,39); no promocionadas −2,42 (−4,50 a −0,01). Bloque 10 |

### 2.4 · Supuestos: pendiente
Hay que decir cuáles se pueden revisar con los datos. Punto de partida, tomado del paso 25 (todavía sin discutir ni revisar en los datos reales):

| Supuesto | ¿Se puede revisar? |
|---|---|
| Grupos comparables y tendencias paralelas | En parte: meses previos y visita falsa |
| El efecto en los 1000 nuevos es como el de los que entraron a una lista | En parte, revisado: vale para las categorías 1 a 3 (78 % de las recetas); para la 4 y la 5 no se puede medir. **Ojo:** varios de los que más recetan hoy eran de categoría 4 o 5 en los meses 1 a 8. El primero de la lista receta 3.157 por año y era de categoría 4. Crecieron muchísimo (¿consultorio nuevo?, ¿un código que agrupa una institución?) y son justo el grupo donde el efecto no está medido. Además, 187 de la lista ya tuvieron visita y el laboratorio los dejó: el efecto en ellos podría ser menor |
| El volumen de cada médico no cambia | Sí, revisado: elegir con un año y mirar el siguiente da una caída adicional del 6 al 9 %; se descuenta un 7 % |
| El efecto llega pronto y dura | En parte: curvas (no se sabe el mes de entrada) |
| Los representantes nuevos visitan como los actuales | No |
| Lo que ganan las promocionadas no lo pierden otras marcas de A | Sí, revisado: las no promocionadas no bajan (+2,56), así que no hay canibalización |

## 3 · Decisiones tomadas

No se borran.

| Fecha | Decisión | Motivo |
|---|---|---|
| 07/12/2026 | Usar este `HANDOFF.md`, en la carpeta del TP, como registro entre sesiones | Retomar el trabajo sin perder contexto |
| 18/12/2026 | Duda 1: el número principal son las recetas de las **promocionadas**; el **total de A** se informa al lado como control | No hay canibalización (las no promocionadas suben, +2,56), pero esa suba no pasa la prueba y no se le puede atribuir a la visita. Sumarla daría el número más alto y más difícil de defender |
| 18/12/2026 | Duda 7: el efecto se informa como **rango, de +5,29 (triple diferencia: promocionadas menos no promocionadas) a +7,85 (DiD entre comparables)**, con un número central (el punto medio) y el intervalo amplio (0,95 a 10,90) | Los extremos son las dos explicaciones del +2,56: arrastre (el efecto está bien medido) u otra causa (hay que restarla). A-06, con la misma molécula que A-01 y A-04, aporta 0,95 de los 2,56: sugiere que hay algo de arrastre, pero no lo explica todo |
| 18/12/2026 | Duda 2: **todas las cuentas en recetas del archivo**; el factor de 4 a 5 se aplica una sola vez, en la respuesta final, como rango: el piso × 4 y el techo × 5 (lo mismo con los extremos del intervalo) | El factor no es azar de los médicos: no se mezcla con el bootstrap. Así queda separado lo que se midió de lo que se supuso. La gerencia necesita el número de mercado para compararlo con el costo |
| 18/12/2026 | Duda 6: el volumen sale de los **meses 21 a 32** (sirven para elegir a los 1000 y para proyectar), **descontando un 7 % por regresión a la media** | Hay que tomar 12 meses seguidos por la estacionalidad (picos en los meses 12 y 24). El mercado se estabilizó desde el mes 17. Elegir con un año y mirar el siguiente da una caída adicional de los elegidos del 6 al 9 % (tres ventanas), sin contar lo que cambia el mercado |
| 18/12/2026 | Duda 3: las historias mixtas (001, 010, 101, 110) **quedan fuera** de la estimación y no se usan como prueba | Ninguna tiene un antes y un después limpios. Sumar 001 a «nunca» contamina el control; sumarlo a «empezó» diluye el efecto (paso 22, «Para tocar»). Se probó usar 001 como prueba y se descartó: con 171 médicos tiene poco poder |
| 18/12/2026 | Duda 4: **un solo efecto (el rango) para los 1000**; el supuesto se presenta como revisado en parte, con la tabla del efecto por categoría | El 78 % de las recetas de los 1000 que más recetan viene de las categorías 1 a 3, donde el efecto está medido y no cambia con el volumen (+7,33, +5,30, +8,81). Para las categorías 4 y 5 (22 %) no hay forma de medirlo |
| 18/12/2026 | Duda 5: **sólo entran los médicos con recetas en los dos períodos** (240 de «empezó» y 1.209 de «nunca»). Reemplaza la decisión de conservarlos con 0. Con esto, el rango de la duda 7 queda en **+4,44 a +6,24** | El 38 % de «nunca» no tiene recetas en el después, contra el 7 % de «empezó»: el cambio mezclaba el efecto con quiénes dejaron de recetar. Al sacarlos pasa la prueba de las no promocionadas. Además se parece más al plan, que elige médicos activos. Supuesto: la visita no cambia si un médico sigue recetando |
| 18/12/2026 | Lista: **ranking puro**, los 1000 candidatos que más recetan en los meses 21 a 32, **incluidos los 187 que tuvieron visita antes** (108 «dejó», 60 «110» y 19 «010»), sin cuenta de sensibilidad | La guía define como candidato a quien no está en la foto C. Al dejar de visitar, el share de las promocionadas cae (−3,28), así que volver a visitarlos tiene sentido. Sin ellos habría 16 % menos de recetas |

Decisiones de análisis que ya usa `entrega.ipynb`. Son provisorias: falta confirmarlas con el grupo.

| Decisión | Motivo |
|---|---|
| Método: diferencia en diferencias del share de las promocionadas | Es el de los notebooks 22 a 24 |
| Tratado: «empezó» (011). Control: «nunca» (000) | «Empezó» es lo más parecido al plan: no recibía visitas y pasó a recibirlas |
| No usar por ahora las historias 001, 010, 101 y 110 | No dan un antes y un después claros |
| Antes: meses 1 a 8. Después: meses 24 a 32 | Entre 9 y 23 no se sabe en qué mes entró cada médico |
| Conservar con 0 a los médicos sin recetas en un período (**reemplazada el 18/12**, duda 5) | No perderlos de la tabla |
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
| Total de A entre comparables | +10,41 (6,23 a 14,30) | cuenta aparte, 18/12 |
| Visita falsa, no promocionadas, entre comparables | −0,41 (−1,91 a 1,04) | cuenta aparte, 18/12 |
| Visita falsa, total de A, entre comparables | +1,04 (−0,95 a 3,33) | cuenta aparte, 18/12 |
| Triple diferencia (promocionadas − no promocionadas), entre comparables | +5,29 (0,95 a 8,56) | cuenta aparte, 18/12 |
| Visita falsa de la triple diferencia | +1,85 (−0,41 a 4,19) | cuenta aparte, 18/12 |
| Regresión a la media del volumen (elegir 1000 con un año y mirar el siguiente, menos la variación de todos los candidatos) | 1–12 → 13–24: −8,6 %; 5–16 → 17–28: −6,5 %; 9–20 → 21–32: −6,2 % | cuenta aparte, 18/12 |
| Efecto en las promocionadas por categoría, entre comparables (sólo médicos activos) | Cat. 1: +6,64 (3,12 a 11,02); cat. 2: +4,78 (0,23 a 8,44); cat. 3: +8,39 (2,47 a 13,18); cat. 4 y 5: +1,80 (−9,61 a 13,07) | bloque 9 |
| Los 1000 candidatos que más recetan (meses 21 a 32), por categoría de los meses 1 a 8 | 148 / 295 / 338 / 109 / 110 médicos; 78 % de sus recetas en las categorías 1 a 3. 187 ya tuvieron visita (108 «dejó» y 79 mixtas) | cuenta aparte, 18/12 |
| **Sólo médicos con recetas en los dos períodos (decisión de la duda 5), entre comparables:** | | bloque 6 |
| Promocionadas | +6,24 (3,59 a 8,72) | ídem |
| No promocionadas | +1,80 (−0,20 a 3,62): pasa justo | ídem |
| Total de A | +8,05 (4,39 a 11,22) | ídem |
| Triple diferencia | +4,44 (1,57 a 7,27) | ídem |
| Visitas falsas: promocionadas / no promocionadas / total de A / triple | +1,34 (−0,35 a 3,04) / −0,40 (−1,72 a 0,94) / +0,94 (−1,00 a 3,17) / +1,74 (−0,39 a 3,72) | ídem |
| Sin recetas en el después | «Empezó»: 26 de 350 (7 %). «Nunca»: 986 de 2.626 (38 %) | ídem |
| 001 como prueba (elegidos sin visita todavía, 1–8 contra 13–24), no se usa | +1,49 (−1,95 a 4,69) | cuenta aparte, 18/12 |
| No promocionadas, marca por marca (todos los médicos) | A-06 +0,95; A-10 +0,39; A-12 +0,37; A-05 +0,34; el resto, menos de 0,25 cada una | cuenta aparte, 18/12 |
| No promocionadas, marca por marca (sólo médicos activos) | A-06 +0,85 (casi la mitad del +1,80); A-12 +0,30; A-13 +0,25; A-10 +0,23; el resto, menos de 0,20 | bloque 9 |
| DiD simple y visita falsa, sólo médicos activos | +3,18 (0,20 a 6,17) y +1,12 (−0,22 a 2,57) | bloque 5 |

Cuenta aparte del 18/12 (todavía no está en el notebook): los 1000 candidatos que más recetan (meses 21 a 32) suman 89.103 recetas del archivo por año. Con el efecto provisorio son ≈ 7.000 promocionadas y ≈ 9.300 del total de A (cuenta anterior a las dudas 5 y 6; ver sección 2.2 para el rango vigente).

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
5. **Entender por qué no pasa la prueba de las no promocionadas** y por qué el efecto sube de +4,23 a +7,85 entre comparables. **En parte resuelto el 18/12:** al quedarse con los médicos que recetan en los dos períodos, la prueba pasa justo (+1,80, de −0,20 a 3,62). Para probar: sumar `recetaba_antes` a los casilleros, pesar por cantidad de médicos y ver qué casilleros empujan el resultado.
6. Revisar la categoría en la visita falsa: se calcula con los meses 1 a 8, que incluyen su propio «después» (5 a 8).
7. ~~Correr la prueba con los que dejaron de recibir visitas.~~ **Hecho** (bloque 10).
8. ~~Dibujar el grafo causal.~~ **Hecho** (celda GRAFO).
9. ~~Elegir los 1000 médicos y pasar de puntos de share a recetas por año, con intervalo.~~ **Hecho** (bloque 8).
10. ~~Escribir los supuestos, las conclusiones y el texto del notebook.~~ **Hecho.**
11. Revisar que el notebook corra de principio a fin (**corre sin errores**, 18/12), completar el nombre del grupo y entregar.

Entorno: hay un `.venv` en la carpeta del TP con `numpy`, `pandas` y `matplotlib`.

## 6 · Dudas abiertas

1. ~~«Recetas ganadas por el laboratorio»: ¿alcanza con las promocionadas o hay que descontar lo que pierdan las otras marcas de A?~~ **Resuelta el 18/12** (sección 3): promocionadas como número principal y total de A como control.
2. ~~¿Informar en recetas del archivo, del mercado o ambas?~~ **Resuelta el 18/12** (sección 3): cuentas en el archivo; mercado (× 4 a × 5) sólo al final.
3. ~~Las historias mixtas: ¿se usan o se excluyen?~~ **Resuelta el 18/12** (sección 3): se excluyen.
4. ~~¿Hasta dónde vale trasladarles a los candidatos el efecto medido en los que entraron a una lista?~~ **Resuelta el 18/12** (sección 3): un solo efecto, supuesto revisado en parte.
5. ~~¿Cómo tratar a los médicos sin recetas en el antes o el después?~~ **Resuelta el 18/12** (sección 3): sólo entran los que recetan en los dos períodos.
6. ~~¿Qué año base usar para el volumen futuro?~~ **Resuelta el 18/12** (sección 3): meses 21 a 32, con un descuento del 7 % por regresión a la media.
7. ~~Si la prueba de las no promocionadas sigue sin pasar, ¿cómo se informa el efecto?~~ **Resuelta el 18/12** (sección 3): rango de +5,29 a +7,85.

## Historial de sesiones

- se creó este documento a partir de la guía, el LEEME y los notebooks 21 a 26. No se hizo análisis ni se modificaron notebooks ni datos.
- se repasó la consigna (guía + notebooks 21 a 26) para explicarla. Se marcó como resuelto el pendiente 1 (lectura de `recetas.csv.gz`). No se hizo análisis.
- se actualizó este documento con lo hecho en `entrega.ipynb` (bloques 1 a 6): decisiones provisorias, primeros resultados y pruebas. Se volvió a ejecutar el código y dio los mismos números. No se modificaron notebooks ni datos.
- 18/12: se resolvió la duda 1 (promocionadas como número principal, total de A como control). Se calcularon el total de A y las visitas falsas de no promocionadas y total de A, fuera del notebook. No se modificó el notebook.
- 18/12: se resolvió la duda 7 (rango de +5,29 a +7,85, con número central). Se calcularon la triple diferencia y las no promocionadas marca por marca, fuera del notebook.
- 18/12: se resolvió la duda 2 (cuentas en el archivo, mercado sólo al final).
- 18/12: se resolvió la duda 6 (meses 21 a 32, menos 7 % por regresión a la media). Se midió la regresión a la media en tres ventanas, fuera del notebook.
- 18/12: se resolvió la duda 3 (las historias mixtas quedan fuera). Se probó el 001 como prueba, pero no se va a usar.
- 18/12: se resolvió la duda 4 (un solo efecto, supuesto revisado en parte con el efecto por categoría).
- 18/12: se resolvió la duda 5 (sólo médicos con recetas en los dos períodos). Cambian los números: el rango del efecto queda en +4,44 a +6,24. Todas las dudas quedaron resueltas. Las cuentas siguen fuera del notebook.
- 18/12: se pasaron al notebook todas las decisiones de las dudas 1 a 7 (bloques 3, 5 y 6 modificados; bloques 7, 8 y 9 nuevos). Corre de principio a fin y da los mismos números que las cuentas aparte.
- 18/12: se decidió la lista (ranking puro, con los 187 que tuvieron visita antes). Se agregaron al notebook la tabla de la lista (bloque 8) y la prueba de dejar de visitar (bloque 10). `comparables` acepta ahora otro tratado y otro control. Los números del efecto no cambiaron.
- 18/12: se dibujó el grafo causal (celda nueva después del bloque 1, con función propia en el estilo de `dibujo.py`, sin modificar los archivos de la cátedra). Se anotó en los supuestos el riesgo de los médicos que crecieron mucho y de los 187 que ya tuvieron visita.
- 18/12: se escribió el texto del notebook (22 celdas de texto). Corre de principio a fin sin errores. Falta el nombre del grupo.
