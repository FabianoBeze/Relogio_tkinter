import tkinter as tk
import time 

def criar_janela():
    janela = tk.Tk()
    janela.title("relogio digital")
    janela.geometry("300x150")
    return janela

def criar_rotulo(janela):
    rotulo = tk.Label(janela , font=("ariel" , 30), fg= "blue")
    rotulo.pack(expand=True)
    return rotulo

def atualizar_relogio(rotulo, janela):
    hora_atual = time.strftime("%H:%M:%S")
    rotulo.config (text=hora_atual)
    janela.after(1000, atualizar_relogio , rotulo , janela)

def main(): 
    janela = criar_janela()
    rotulo = criar_rotulo(janela)
    atualizar_relogio(rotulo , janela)
    janela.mainloop()

main()