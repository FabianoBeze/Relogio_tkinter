import tkinter as tk
import random
import time

tempo = 0
rodando = True

def pausar():
    global rodando
    rodando = False

def continuar():
    global rodando
    rodando = True

def atualizar():
    cores = ["red", "blue", "green", "purple", "orange"]
    rotulo.config(fg=random.choice(cores))
    global tempo
    if rodando:
        tempo += 1
        minutos, segundos = divmod(tempo, 60)
        horas, minutos = divmod(minutos, 60)
        rotulo.config(text=f"{horas:02}:{minutos:02}:{segundos:02}")
    janela.after(1000, atualizar)

   
janela = tk.Tk()
rotulo = tk.Label(janela, font=("Arial", 30))
botao_pausar = tk.Button(text="Pausar", command=pausar)
botao_pausar.pack()
botao_continuar = tk.Button(text="Continuar", command=continuar)
botao_continuar.pack()
rotulo.pack()
atualizar()
janela.mainloop()