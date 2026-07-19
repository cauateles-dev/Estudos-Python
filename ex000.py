from tkinter import *
janela = Tk()

janela.geometry("300x200")
janela.title("Triângulos")



texto = Label(janela, text="Clique aqui para ver os triângulos")
texto.grid(column=2, row=2)


botao = Button(janela, text="Veja a existência dos triângulos aqui", command=janela.destroy)
botao.grid(column=2, row=3)
janela.mainloop()

