import tkinter as tk
from tkinter import messagebox
import random

# Lista ampliada de palavras
PALAVRAS = [
    "fruta", "piano", "nuvem", "livro", "fosco", "papel", "blusa", "terra",
    "norte", "feliz", "casal", "noite", "verde", "claro", "arroz", "vapor",
    "velho", "jogar", "lente", "rosto", "botar", "sonho", "canto", "moeda",
    "puxar", "falar", "andar", "santo", "pacto", "livre", "manso", "salto",
    "justo", "folga", "prato", "pente", "limpo", "carta", "grave", "dança",
    "terno", "tonto", "tanta", "canva", "pedra", "canal", "clube",
    "pedro", "navio", "odeio", "manto",
    "lindo", "junto", "coisa", "surto", "susto", "manda", "ganso",
    "burro", "jegue", "zebra", "anexo", "vazio", "peito", "carne",
    "aluno", "pinça", "skoll", "droga", "simba", "jason",
    "chute", "olhos", "molho", "milho", "murro", "telas", "pelos", "chita",
]

CORES = {
    'correta': '#6aaa64',
    'existe': '#c9b458',
    'errada': '#3a3a3c',
    'fundo': '#2d2d2d',
    'texto': '#ffffff',
    'teclado': '#555555',
    'tecla_texto': '#ffffff'
}


class TermoGUI:
    def __init__(self, root):
        self.root = root
        self.root.title("Termo - Jogo de Palavras")
        self.root.configure(bg=CORES['fundo'])

        self.palavra_secreta = random.choice(PALAVRAS)

        # Frames para organização
        self.main_frame = tk.Frame(self.root, bg=CORES['fundo'])
        self.main_frame.pack(pady=20)

        self.keyboard_frame = tk.Frame(self.root, bg=CORES['fundo'])
        self.keyboard_frame.pack(pady=10)

        self.control_frame = tk.Frame(self.root, bg=CORES['fundo'])
        self.control_frame.pack(pady=10)

        self.tentativas = 0
        self.posicao_letra = 0
        self.palavra_atual = ''
        self.caixas = [[None for _ in range(5)] for _ in range(6)]

        self.criar_interface()
        self.criar_teclado_virtual()
        self.criar_botao_reiniciar()

    def criar_interface(self):
        for i in range(6):
            for j in range(5):
                lbl = tk.Label(
                    self.main_frame, text='', width=2, height=1,
                    font=('Helvetica', 24, 'bold'),
                    bg=CORES['fundo'], fg=CORES['texto'],
                    relief='solid', bd=2
                )
                lbl.grid(row=i, column=j, padx=5, pady=5)
                self.caixas[i][j] = lbl

    def criar_teclado_virtual(self):
        letras_linha1 = "QWERTYUIOP"
        letras_linha2 = "ASDFGHJKLÇ"
        letras_linha3 = "ZXCVBNM"

        self.teclas = []

        self.linha1 = tk.Frame(self.keyboard_frame, bg=CORES['fundo'])
        self.linha1.pack(pady=2)
        for letra in letras_linha1:
            self.teclas.append(self.criar_botao_tecla(self.linha1, letra))

        self.linha2 = tk.Frame(self.keyboard_frame, bg=CORES['fundo'])
        self.linha2.pack(pady=2)
        for letra in letras_linha2:
            self.teclas.append(self.criar_botao_tecla(self.linha2, letra))

        self.linha3 = tk.Frame(self.keyboard_frame, bg=CORES['fundo'])
        self.linha3.pack(pady=2)

        btn_apagar = tk.Button(self.linha3, text="⟵", width=4, height=1,
                               bg=CORES['teclado'], fg='white',
                               font=('Helvetica', 10, 'bold'), command=self.apagar_letra)
        btn_apagar.pack(side='left', padx=2)

        for letra in letras_linha3:
            self.teclas.append(self.criar_botao_tecla(self.linha3, letra))

        btn_enter = tk.Button(self.linha3, text="ENTER", width=6, height=1,
                              bg=CORES['teclado'], fg='white',
                              font=('Helvetica', 10, 'bold'), command=self.enviar_tentativa)
        btn_enter.pack(side='left', padx=2)

        self.botao_apagar = btn_apagar
        self.botao_enter = btn_enter

    def criar_botao_tecla(self, parent, letra):
        btn = tk.Button(
            parent, text=letra, width=3, height=1,
            bg=CORES['teclado'], fg=CORES['tecla_texto'],
            font=('Helvetica', 10, 'bold'),
            command=lambda l=letra: self.adicionar_letra(l)
        )
        btn.pack(side='left', padx=2)
        return btn

    def criar_botao_reiniciar(self):
        btn_reiniciar = tk.Button(self.control_frame, text="Reiniciar Jogo",
                                  bg="#888888", fg="white", font=('Helvetica', 10, 'bold'),
                                  command=self.reiniciar_jogo)
        btn_reiniciar.pack()

    def adicionar_letra(self, letra):
        if self.posicao_letra < 5 and self.tentativas < 6:
            lbl = self.caixas[self.tentativas][self.posicao_letra]
            lbl.config(text=letra.upper())
            self.palavra_atual += letra.lower()
            self.posicao_letra += 1

    def apagar_letra(self):
        if self.posicao_letra > 0:
            self.posicao_letra -= 1
            self.palavra_atual = self.palavra_atual[:-1]
            lbl = self.caixas[self.tentativas][self.posicao_letra]
            lbl.config(text='')

    def enviar_tentativa(self):
        if len(self.palavra_atual) != 5:
            messagebox.showwarning("Incompleto", "A palavra deve ter 5 letras.")
            return

        secreta_temp = list(self.palavra_secreta)
        resultado = ['errada'] * 5

        for i in range(5):
            if self.palavra_atual[i] == self.palavra_secreta[i]:
                resultado[i] = 'correta'
                secreta_temp[i] = None

        for i in range(5):
            if resultado[i] == 'correta':
                continue
            if self.palavra_atual[i] in secreta_temp:
                resultado[i] = 'existe'
                secreta_temp[secreta_temp.index(self.palavra_atual[i])] = None

        for i in range(5):
            lbl = self.caixas[self.tentativas][i]
            lbl.config(bg=CORES[resultado[i]], fg='white')

        if self.palavra_atual == self.palavra_secreta:
            messagebox.showinfo("Parabéns!", "Você acertou a palavra!")
            self.desativar_teclado()
            return

        self.tentativas += 1
        self.posicao_letra = 0
        self.palavra_atual = ''

        if self.tentativas == 6:
            messagebox.showinfo("Fim de jogo", f"A palavra era: {self.palavra_secreta.upper()}")
            self.desativar_teclado()

    def desativar_teclado(self):
        for btn in self.teclas:
            btn.config(state='disabled')
        self.botao_apagar.config(state='disabled')
        self.botao_enter.config(state='disabled')

    def reiniciar_jogo(self):
        self.palavra_secreta = random.choice(PALAVRAS)
        self.tentativas = 0
        self.posicao_letra = 0
        self.palavra_atual = ''

        for i in range(6):
            for j in range(5):
                lbl = self.caixas[i][j]
                lbl.config(text='', bg=CORES['fundo'], fg=CORES['texto'])

        for btn in self.teclas:
            btn.config(state='normal')
        self.botao_apagar.config(state='normal')
        self.botao_enter.config(state='normal')


# Iniciar o jogo
if __name__ == "__main__":
    root = tk.Tk()
    app = TermoGUI(root)
    root.minsize(400, 600)
    root.mainloop()
