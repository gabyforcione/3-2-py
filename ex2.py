def semafaro(carros_passando, carros_parados):
    if carros_passando >= carros_parados:
        return "Verde"
    else:
        return "Vermelho"
