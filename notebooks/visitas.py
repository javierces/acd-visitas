"""El mundo de juguete de las visitas (pasos 21 a 25) y la lectura de los datos reales (paso 26).

La máquina es la misma que se escribe a la vista en el paso 21. Acá queda como función para no repetirla.
"""
import numpy as np
import pandas as pd

MESES = 32
CORTES = {"A": 8, "B": 24, "C": 32}
EFECTO = 0.05          # la visita suma 5 puntos al share de las marcas promocionadas


def armar_mundo(n=20000, semilla=21, visitar_ademas=None, meses=MESES):
    """Devuelve (medicos, recetas, visitas, verdad).

    medicos: una fila por médico (id_medico, matricula_nueva).
    recetas: una fila por médico y mes (recetas, promocionadas, no_promocionadas).
    visitas: las tres fotos de las listas (corte, mes, id_medico).
    verdad:  lo que en los datos reales no se ve (afinidad, mes en que entró o salió de la lista).
    visitar_ademas: ids de médicos que además entran a la lista en el mes 33 (para hacer la intervención).
    """
    rng = np.random.default_rng(semilla)
    U_M, U_V, U_F = rng.uniform(size=n), rng.normal(size=n), rng.normal(size=n)
    U_A, U_B, U_S = rng.normal(size=n), rng.normal(size=n), rng.uniform(size=n)
    U_E = rng.integers(10, 23, size=n)

    matricula_nueva = (U_M < 0.40).astype(int)
    volumen = np.exp(2.9 + 0.7 * U_V - 0.3 * matricula_nueva)             # recetas por mes
    afinidad = U_F                                                        # no está en los datos

    # la lista del mes 8: los que más recetan y los que ya recetan marcas de A
    puntaje_A = np.log(volumen) + 0.5 * afinidad + 0.5 * U_A
    en_A = puntaje_A > np.quantile(puntaje_A, 0.60)
    # entre el mes 8 y el 24 el laboratorio amplía la lista: suma médicos de matrícula nueva y de mucho volumen
    puntaje_B = np.log(volumen) + 1.2 * matricula_nueva + 0.9 * U_B
    entra = ~en_A & (puntaje_B > np.quantile(puntaje_B[~en_A], 0.85))
    sale = en_A & (U_S < 0.08)                                            # su representante se fue
    mes_cambio = np.where(entra | sale, U_E, 0)                           # entre el 10 y el 22; no está en los datos

    mes = np.arange(1, meses + 1)
    visitado = np.zeros((n, meses), bool)
    visitado[en_A & ~sale] = True
    visitado[sale] = mes[None, :] < mes_cambio[sale, None]
    visitado[entra] = mes[None, :] >= mes_cambio[entra, None]
    if visitar_ademas is not None:
        visitado[np.asarray(visitar_ademas)] |= mes[None, :] >= 33

    base = np.clip(0.10 + 0.04 * afinidad, 0.01, 0.60)
    moda = 0.12 * matricula_nueva[:, None] * mes[None, :] / 32            # una marca nueva crece entre los de matrícula nueva
    p_promo = base[:, None] + moda + EFECTO * visitado
    recetas = rng.poisson(volumen[:, None], size=(n, meses))
    promocionadas = rng.binomial(recetas, p_promo)
    no_promocionadas = np.minimum(rng.binomial(recetas, 0.06), recetas - promocionadas)

    ids = np.arange(n)
    medicos = pd.DataFrame({"id_medico": ids, "matricula_nueva": matricula_nueva})
    tabla = pd.DataFrame({"id_medico": np.repeat(ids, meses), "mes": np.tile(mes, n), "recetas": recetas.ravel(),
                          "promocionadas": promocionadas.ravel(), "no_promocionadas": no_promocionadas.ravel()})
    fotos = [pd.DataFrame({"corte": c, "mes": m, "id_medico": ids[visitado[:, m - 1]]}) for c, m in CORTES.items()]
    verdad = pd.DataFrame({"id_medico": ids, "afinidad": afinidad, "volumen": volumen, "mes_cambio": mes_cambio})
    return medicos, tabla, pd.concat(fotos, ignore_index=True), verdad


def grupos(medicos, visitas):
    """A cada médico, su grupo según las tres fotos: siempre, empezó, dejó, nunca (u «otro»)."""
    en = {c: medicos.id_medico.isin(visitas.loc[visitas.corte == c, "id_medico"]) for c in "ABC"}
    g = pd.Series("otro", index=medicos.index)
    g[~en["A"] & ~en["B"] & ~en["C"]] = "nunca"
    g[en["A"] & en["B"] & en["C"]] = "siempre"
    g[~en["A"] & en["B"] & en["C"]] = "empezó"
    g[en["A"] & ~en["B"] & ~en["C"]] = "dejó"
    return g.values


def periodos(recetas, antes, despues):
    """Una fila por médico: sus recetas de antes y de después. antes y despues son pares (desde, hasta) de meses."""
    columnas = ["recetas", "promocionadas", "no_promocionadas"]
    a = recetas[recetas.mes.between(*antes)].groupby("id_medico")[columnas].sum().add_suffix("_antes")
    d = recetas[recetas.mes.between(*despues)].groupby("id_medico")[columnas].sum().add_suffix("_despues")
    return a.join(d).reset_index()


def did(t, que="promocionadas", tratado="empezó", control="nunca"):
    """Diferencia en diferencias del share de `que`, en puntos. t: la tabla de `periodos` con la columna grupo."""
    s = t.groupby("grupo")[[f"{que}_antes", "recetas_antes", f"{que}_despues", "recetas_despues"]].sum()
    antes = 100 * s[f"{que}_antes"] / s.recetas_antes
    despues = 100 * s[f"{que}_despues"] / s.recetas_despues
    cambio = despues - antes
    return cambio[tratado] - cambio[control]


def did_por_estratos(t, por, que="promocionadas", tratado="empezó", control="nunca", minimo=5):
    """La misma cuenta dentro de cada estrato (médicos iguales en las columnas `por`), promediada con el peso de
    cuántos médicos del grupo tratado tiene cada estrato. Devuelve (efecto, tabla por estrato)."""
    filas = []
    for clave, d in t.groupby(por):
        n_t, n_c = (d.grupo == tratado).sum(), (d.grupo == control).sum()
        if n_t >= minimo and n_c >= minimo:
            filas.append((*np.atleast_1d(clave), n_t, n_c, did(d, que, tratado, control)))
    tabla = pd.DataFrame(filas, columns=[*por, tratado, control, "diferencia_en_diferencias"])
    return (tabla.diferencia_en_diferencias * tabla[tratado]).sum() / tabla[tratado].sum(), tabla


def intervalo(t, cuenta, veces=300, semilla=0):
    """Intervalo del 95 % volviendo a sortear médicos (con reposición) y repitiendo la cuenta."""
    rng = np.random.default_rng(semilla)
    valores = [cuenta(t.iloc[rng.integers(0, len(t), len(t))]) for _ in range(veces)]
    return tuple(np.percentile(valores, [2.5, 97.5]))


def leer_reales(carpeta="datos/"):
    """Los cuatro archivos del desafío."""
    return (pd.read_csv(carpeta + "medicos.csv"), pd.read_csv(carpeta + "recetas.csv.gz"),
            pd.read_csv(carpeta + "marcas.csv"), pd.read_csv(carpeta + "visitas.csv"))
