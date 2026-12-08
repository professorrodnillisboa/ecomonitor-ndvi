import numpy as np
from sklearn.ensemble import RandomForestClassifier

# Carregar dados de imagem de satélite (NDVI)
def analisar_desmatamento(imagem_ndvi):
    limiar_floresta = 0.4
    limiar_alerta = 0.2

    if imagem_ndvi >= limiar_floresta:
        return "Floresta Preservada"
    elif imagem_ndvi >= limiar_alerta:
        return "Área de Alerta"
    else:
        return "Desmatamento Detectado"

# Exemplo de aplicação
resultado = analisar_desmatamento(0.15)
print(f"Classificação: {resultado}")
