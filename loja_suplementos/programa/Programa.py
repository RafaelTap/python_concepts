import PySimpleGUI as sg

data = []
titulos = ["lote", "produto", "fornecedor"]

layout = [
    [sg.Text(titulos[0]), sg.Input(size=5, key= titulos[0])],
    [sg.Text(titulos[1]), sg.Input(size=20, key= titulos[1])],

    []]
