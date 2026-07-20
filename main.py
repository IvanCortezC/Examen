from os import system
from funciones import *

gamehub = []

juegos = {
    'J001': ['Grand Theft Auto VI', 'PS5', 'Mundo Abierto', 'M', True, 'Rockstar Games'], 
    'J002': ['World of Warcraft', 'PC', 'MMO', 'E', True, 'Blizzard'],
    'J003': ['Need for Speed', 'Xbox', 'Carreras', 'E', True, 'EA'],
    'J004': ['The Legend of Zelda', 'Nintendo Switch', 'MundoAbierto', 'M', False, 'Nintendo'] ,
    'J005': ['Mario Maker 2', 'Nintendo Switch', 'Plataformas', 'M', False, 'Nintendo'] ,
    'J006': ['God of War Laufey', 'PS5', 'Aventuras', 'M', False, 'Santa Monica Studios'] ,
    'J007': ['Gears 5', 'Xbox', 'Disparos', 'M', True, 'Microsoft'] ,
    'J008': ['Hollow Knight: Silksong', 'PC', 'Metroidvania', 'E', False, 'Team Cherry'] ,
    'J009': ['Devil May Cry 5', 'PC', 'Hack n Slash', 'T', False, 'Capcom'] ,
    'J010': ['Resident Evil Requiem', 'PC', 'Terror', 'M', False, 'Capcom'] 
}

inventario = {
    'J001': [79990, 30],
    'J002': [24990, 12],
    'J003': [9990, 10],
    'J004': [69990, 24],
    'J005': [69990, 6],
    'J006': [59990, 15],
    'J007': [49990, 9],
    'J008': [10500, 19],
    'J009': [4990, 4],
    'J010': [46990, 27]
}



while True:
    print("=== MENÚ PRINCIPAL ===")
    print("1. Stock por plataforma")
    print("2. Búsqueda de juegos por rango de precio")
    print("3. Actualizar precio de juego")
    print("4. Agregar juego")
    print("5. Eliminar juego")
    print("6. Salir")
    opc = leer_opcion()
    match(opc):
        case 1:
            stock_plataforma(gamehub)
        case 2:
            busqueda_precio(gamehub)
        case 3:
            actualizar_precio(gamehub)
        case 4:
            agregar_juego(gamehub)
        case 5:
            eliminar_juego(gamehub)
        case 6:
            print("Programa finalizado")
            break
