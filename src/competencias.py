def calcular_puntajes_ronda(scores):
    puntajes = {}

    for participante, jueces in scores.items():
        total = sum(jueces.values())
        puntajes[participante] = total

    return puntajes


def obtener_ganador(puntajes):
    ganador = max(puntajes, key=puntajes.get)
    return ganador, puntajes[ganador]


def inicializar_ranking(participantes):
    ranking = {}

    for nombre in participantes:
        ranking[nombre] = {
            "total": 0,
            "wins": 0,
            "best": 0,
            "rondas": 0
        }

    return ranking


def actualizar_ranking(ranking, puntajes_ronda):
    for participante, puntaje in puntajes_ronda.items():
        ranking[participante]["total"] += puntaje
        ranking[participante]["rondas"] += 1

        if puntaje > ranking[participante]["best"]:
            ranking[participante]["best"] = puntaje


def mostrar_tabla(ranking):
    tabla = []

    for nombre, datos in ranking.items():
        promedio = datos["total"] / datos["rondas"]

        tabla.append((
            nombre,
            datos["total"],
            datos["wins"],
            datos["best"],
            promedio
        ))

    tabla.sort(key=lambda x: x[1], reverse=True)

    print(f"{'Cocinero':<12} {'Puntaje':<8} {'Ganadas':<8} {'Mejor':<8} {'Promedio':<10}")
    print("-" * 55)

    for nombre, total, wins, best, promedio in tabla:
        print(f"{nombre:<12} {total:<8} {wins:<8} {best:<8} {promedio:<10.1f}")

    print()


def simular_competencia(rounds):
    participantes = rounds[0]["scores"].keys()
    ranking = inicializar_ranking(participantes)

    for numero_ronda, ronda in enumerate(rounds, start=1):
        print(f"Ronda {numero_ronda} - {ronda['theme']}")

        puntajes_ronda = calcular_puntajes_ronda(ronda["scores"])
        ganador, puntaje_ganador = obtener_ganador(puntajes_ronda)

        actualizar_ranking(ranking, puntajes_ronda)
        ranking[ganador]["wins"] += 1

        print(f"Ganador: {ganador} ({puntaje_ganador} pts)")
        mostrar_tabla(ranking)

    print("TABLA FINAL")
    mostrar_tabla(ranking)