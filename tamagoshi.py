#bichinho virtual 

class tamagoshi:
    def __init__(self, nome, fome, saúde, idade, tédio):
        self.nome = Xuxuzinho
        self.fome = 0
        self.saúde = 100
        self.idade = 0
        self.tédio = 0

    def alimentar(self, quantidade):
        if (quantidade >=0) and (quantidade <=100):
            self.fome -= self.fome * (quantidade / 100)

    def brincar(self, quantidade):
        if (quantidade >= 0) and (quantidade <= 100):
            self.tédio += self.tédio * (quantidade / 100)

    def getHumor(self):
        return((self.fome + self.tédio)/2)
    
    def vida(self):
        if (self.fome > 50 ) or (self.tédio > 60):
            self.saúde -= 10 
        elif 
        