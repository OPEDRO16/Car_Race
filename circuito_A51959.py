# Importar o módulo pygame
import pygame, sys
from pygame.locals import *
from math import cos, sin, sqrt, degrees, atan2

# inicialização do módulo pygame
pygame.init()
pygame.mixer.init()

# criação de uma janela
largura = 626
altura  = 417
tamanho = (largura, altura)
janela  = pygame.display.set_mode(tamanho)
pygame.display.set_caption('CarRace da Sandra') #nome da janela
# Nesta janela o ponto (0,0) é o canto superior esquerdo
# e (532-1,410-1) = (531,409) o canto inferior direito.

# número de imagens por segundo
frame_rate = 30

# relógio para controlo do tempo
clock = pygame.time.Clock()

# ler uma imagem em formato bmp
pista = pygame.image.load("circuitoA51959.jpg")
carro = pygame.image.load("faisca.png")
som = pygame.mixer.Sound("som.mp3")
kachow = pygame.mixer.Sound("kachow.mp3")
# Inicializa o tempo
t = 0.0


#########################
# Para escrever o tempo:
font_size = 25
font = pygame.font.Font(None, font_size)  # fonte pré-definida
antialias = True  # suavização
WHITE = (255, 255, 255)  # cor (terno com os valores Red, Green, Blue entre 0 e 255)


##################################
# Exemplo ajustado à pista
# Vel das retas 250
# Vel das curvas 125
def parametrizacao(t):
    if t >= 0:
        resultado = (266, 350, 0)  # start
    if 0 < t <= 0.9:
        resultado = (266 + 250 * t, 350, 0)  # v= 250, reta
    if 0.9<t<=1.9:
        resultado=(491+35*cos(-3*(t-5.5)),  320+30*sin(-3*(t-5.5)),angulo  )
        #138=46*3<v<55*3=165, curva1
    if 1.9<t<=2.9:
        resultado=(474+35*cos(3*(t-5.5)),  256+30*sin(3*(t-5.5)),angulo  )
        #138=46*3<v<55*3=165,curva2
    if 2.9<t<=3.4:
        resultado=(491+35*cos(-3*(t-5.5)),  192+30*sin(-3*(t-5.5)),angulo  )
        #138=46*3<v<55*3=165,curva3
    if 3.4<t<=3.7:
        resultado=(525, 180+140*(-t+3.5),angulo) #v= 250,subida
    if 3.7<t<=4.3:
        resultado=(491+35*cos(-3*(t-3.8)),  155+30*sin(-3*(t-3.8)),angulo)
        #138=46*3<v<55*3=165,curva4
    if 4.3<t<=5.3:
        resultado=(491+27*cos(3*(t+2.5)),  110+13*sin(3*(t+2.5)),angulo  )
        #138=46*3<v<55*3=165,curva5
    if 5.3<t<=6.3:
        resultado=(495+27*cos(-3*(t+2.5)),  74+20*sin(-3*(t+2.5)),angulo  )
        #138=46*3<v<55*3=165,curva6
    if 6.3<t<=6.9:
        resultado=(510-250*(t-6.3),53,angulo) #v= 250,reta2
    if 6.9<t<=7.5:
        resultado=(352+27*cos(-3*(t)),  74+20*sin(-3*(t)),angulo  )
        #138=46*3<v<55*3=165,curva7
    if 7.5<t<=8.6:
        resultado=(336+95*(t-7.6),97+36*(t-7.5),angulo) #v= 250,descida1
    if 8.6<t<=9.3:
        resultado=(405+40*cos(3*(t-6.8)),  160+25*sin(3*(t-6.8)),angulo  )
        #138=46*3<v<55*3=165,curva8
    if 9.3<t<=10.5:
        resultado=(417-124*(t-9.3),193-65*(t-9.3),angulo) #v= 250,subida2
    if 10.5<t<=10.7:
        resultado=(260, 125+180*(-t+10.5),angulo) #v= 250,subida3
    if 10.7<t<=11.3:
        resultado=(225+35*cos(-3*(t-8.7)),  85+30*sin(-3*(t-8.7)),angulo)
        #138=46*3<v<55*3=165,curva9
    if 11.3<t<=11.8:
        resultado=(228-250*(t-11.3),53,angulo) #v= 250,reta2
    if 11.8<t<=12.3:
        resultado=(94+27*cos(-7*(t)),  74+20*sin(-7*(t)),angulo  )
        #138=46*3<v<55*3=165,curva10
    if 12.3<t<=14:
        resultado=(102+95*(t-12.4),106+43*(t-12.4),angulo) #v= 250,descida2
    if 14<t<=14.8:
        resultado=(240+40*cos(3*(t-8.1)),  210+30*sin(3*(t-8.1)),angulo)
        #138=46*3<v<55*3=165,curva11
    if 14.8<t<=15.8:
        resultado=(250-124*(t-14.8),240-59*(t-14.8),angulo) #v= 250,subida2
    if 15.8<t<=16.4:
        resultado=(100+30*cos(-3*(t-15.4)),  196+20*sin(-3*(t-15.4)),angulo  )
        #138=46*3<v<55*3=165,curva12
    if 16.4<t<=16.7:
        resultado=(71, 190+140*(t-16.4),angulo) #v= 250,descida3
    if 16.7<t<=17.2:
        resultado=(107+35*cos(-3*(t-15.7)),  230+30*sin(-3*(t-15.7)),angulo  )
        #138=46*3<v<55*3=165,curva13
    if 17.2<t<=17.8:
        resultado=(112+250*(t-17.2),259,angulo) #v= 250, reta
    if 17.8<t<=18.4:
        resultado=(290+35*cos(-3*(t-16.4)),  230+30*sin(-3*(t-16.4)),angulo  )
        #138=46*3<v<55*3=165,curva14
    if 18.4<t<=20:
        resultado=(355+35*cos(-3*(-t-18.4)),  247+42*sin(-3*(-t-18.4)),angulo  )
        #138=46*3<v<55*3=165, curva15
    if 20<t<=20.9:
        resultado=(325-250*(t-20),289,angulo) #v= 250,reta3
    if 20.9<t<=21.9:
        resultado=(105+35*cos(-3*(t-20.3)),  320+30*sin(-3*(t-20.3)),angulo  )
        #138=46*3<v<55*3=165, curva16
    if 21.9<t<=22.5:
        resultado=(110+250*(t-21.9),350,angulo) #v= 250, reta

    return resultado


def calcular_ponto_parametrizacao(t):
    x1, y1, _ = parametrizacao(t)
    x2, y2, _ = parametrizacao(t + 0.01)  # Pequeno incremento para calcular a inclinação
    angulo = degrees(atan2(y2 - y1, x2 - x1))
    return x1, y1, angulo

#######################

#(A) Se descomentar aqui (e comentar B) vejo onde passou/ rasto da trajetória
# Pois neste caso só junta a pista uma vez,
#no outro caso está sempre a juntar/desenhar a pista
janela.blit(pista, (0, 0)) 

#################################


# Ciclo principal do jogo
while True:
    som.set_volume(0.2)
    som.play()
    kachow.set_volume(0.5)
    kachow.play()
    x, y, angulo = calcular_ponto_parametrizacao(t)
    carro_rotacionado = pygame.transform.rotate(carro, -angulo)
    #janela.blit(pista, (0, 0)) #(B) se descomentar aqui (e comentar (A)) vejo movimento
    janela.blit(carro_rotacionado, (x, y))

    # Calcular velocidade
    x_next, y_next, _ = parametrizacao(t + 0.01)
    velocidade = sqrt((x_next - x)**2 + (y_next - y)**2) / 0.01

    tempo = font.render("t=" + str(int(t)), antialias, WHITE)
    velocidade_texto = font.render("Velocidade: {:.2f}".format(velocidade), antialias, WHITE)

    janela.blit(tempo, (10, 10))
    janela.blit(velocidade_texto, (10, 40))  # Mostrar velocidade abaixo do tempo
    pygame.display.update()
    clock.tick(frame_rate)
    t = t + 0.1

    for event in pygame.event.get():
        # Para sair...
        if event.type == QUIT:
            pygame.quit()
            sys.exit()

        # Ao clicar em qualquer local, o tempo recomeça com t=0
        # evento mouse click botão esquerdo (código = 1)
        elif event.type == pygame.MOUSEBUTTONUP and event.button == 1:
            t = 0

##FAQs:
##Faça uma parametrização e teste no programa,depois faça a seguinte
##            e teste, e continue assim até ao fim.
##            Pois se fizer tudo “no papel” e depois testar no fim,
##            certamente não vai funcionar. 
##
##Quando uma imagem (por exemplo do carro) é colocada no ponto (x,y),
##isso significa que a o canto superior esquerdo dessa imagem
##fica nesse ponto.
         
