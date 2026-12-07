# Problema 4: Catálogo de Videoteca Digital Julian Ladino

def contar_titulos_destacados(catalogo, umbral_calificacion, anio_limite):
    """
    Recorre la matriz del catálogo y cuenta cuántos títulos cumplen
    simultáneamente con la calificación mínima y el año límite.
    """
    contador = 0
    for pelicula in catalogo:
        titulo = pelicula[0]
        anio = pelicula[1]
        calificacion = pelicula[2]
        genero = pelicula[3]

        if calificacion >= umbral_calificacion and anio >= anio_limite:
            contador += 1

    return contador


def main():
    # Matriz con 7 títulos: [Título, Año de lanzamiento, Calificación (1 a 10), Género]
    catalogo_videoteca = [
        ["Dune: Parte Dos", 2024, 8.8, "Ciencia Ficción"],
        ["El Padrino", 1972, 9.2, "Drama"],
        ["Oppenheimer", 2023, 8.5, "Biografía"],
        ["Spider-Man: Across the Spider-Verse", 2023, 8.7, "Animación"],
        ["Matrix", 1999, 8.7, "Ciencia Ficción"],
        ["Intensamente 2", 2024, 7.6, "Animación"],
        ["Interestelar", 2014, 8.7, "Ciencia Ficción"]
    ]

    # Criterios 
    umbral_calificacion = 8.0
    anio_limite = 2020

    # Llamado a la función
    total_cumplen = contar_titulos_destacados(
        catalogo_videoteca, umbral_calificacion, anio_limite
    )

    # resultados
    print("=== INFORME DE CATÁLOGO VIDEOTECA DIGITAL ===")
    print(f"Criterios: Calificación >= {umbral_calificacion} y Año >= {anio_limite}")
    print(f"Número total de títulos que cumplen ambos criterios: {total_cumplen}")


if __name__ == "__main__":
    main()
