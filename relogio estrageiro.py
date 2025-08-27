import tkinter as tk
import time 
import random
import pytz
from datetime import datetime 


def pausar():
    global rodando
    rodando = False

def continuar():
    global rodando
    rodando = True


def criar_janela():
    janela = tk.Tk()
    janela.title("relogio digital")
    janela.geometry("300x150")
    return janela

def criar_rotulo(janela):
    rotulo = tk.Label(janela , font=("ariel" , 30))
    rotulo.pack(expand=True)

    botao = tk.Button(janela , text="Sair" , command=janela.quit)
    botao.pack(side=tk.BOTTOM , pady=10)

    return rotulo

def atualizar_relogio(rotulo, janela):
    
    cores = ["blue", "green", "purple", "orange"]
    rotulo.config(fg=random.choice(cores))
    hora_atual = datetime.now(pytz.timezone("America/new_york")).strftime("%H:%M:%S")
    #rotulo.config (text=f'{time.strftime("%H:%M:%S")}\n{mensagem}')

    hora_atual = int(datetime.now(pytz.timezone("America/New_York")).strftime("%H:%S").split(":")[0])                                                                                        
    if hora_atual < 12:
        mensagem ="Bom dia!!!"
    elif hora_atual < 18:
        mensagem ="Boa Tarde!!!"
    else:
        mensagem ="Boa noite!!!"
    rotulo.config (text=f'{hora_atual}\n{mensagem}')
    janela.after(1000, atualizar_relogio, rotulo , janela)

def main(): 
    global mensagem
    mensagem = ""
    janela = criar_janela()
    rotulo = criar_rotulo(janela)
    atualizar_relogio(rotulo , janela)
    janela.mainloop()

main()