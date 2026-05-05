import tkinter as tk
import random

simbolos =["🍚","☕","🍵","🚨","🍚"]
saldo = 20.0
custo_giro = 2
def girar():
    global saldo
    if saldo < custo_giro:
        resultado_label.config(text="Saldo insuficiente", fg="red")
        return
    saldo -= custo_giro
    resultado =[random.choice(simbolos) for _ in range(3)]
    slot1.config(text=resultado[0])
    slot2.config(text=resultado[1])
    slot3.config(text=resultado[2]) 

    if resultado[0] == resultado[1] == resultado[2] :
        premio = 20
        saldo += premio
        resultado_label.config(text=f"🎉 JACKPOT ! +R$ {premio}", fg="green")          
    else:
        resultado_label.config(text="😭 Tente novamente ...", fg="black")
    saldo_label.config(text=f"Saldo: R$ {saldo:.2f}")
    janela = tk .Tk()
    janela.title("🎰Kassinão do Senai")
    janela.geometry("350x500")
    janela.resizable(False, False)