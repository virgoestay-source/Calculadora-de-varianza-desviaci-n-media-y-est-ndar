import numpy as np

def calculate(lista):
    # Validar que la lista tenga 9 elementos
    if len(lista) != 9:
        raise ValueError("La lista debe contener nueve números")
    
    # Convertir la lista en un arreglo 3x3
    matriz = np.array(lista).reshape(3, 3)
    
    # Construir el diccionario con los cálculos
    calculos = {
        'mean': [
            matriz.mean(axis=0).tolist(),   # media por columnas
            matriz.mean(axis=1).tolist(),   # media por filas
            matriz.mean().item()            # media total
        ],
        'variance': [
            matriz.var(axis=0).tolist(),
            matriz.var(axis=1).tolist(),
            matriz.var().item()
        ],
        'standard deviation': [
            matriz.std(axis=0).tolist(),
            matriz.std(axis=1).tolist(),
            matriz.std().item()
        ],
        'max': [
            matriz.max(axis=0).tolist(),
            matriz.max(axis=1).tolist(),
            matriz.max().item()
        ],
        'min': [
            matriz.min(axis=0).tolist(),
            matriz.min(axis=1).tolist(),
            matriz.min().item()
        ],
        'sum': [
            matriz.sum(axis=0).tolist(),
            matriz.sum(axis=1).tolist(),
            matriz.sum().item()
        ]
    }
    
    return calculos