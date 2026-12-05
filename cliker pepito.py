import pygame 
pygame.init()
fenetre = pygame.display.set_mode((800,800)) #creation de la page 

en_cours = True
bouton = pygame.Rect(300,600,200,150) #creation d'un bouton rouge avec sa position
while en_cours:
    for event in pygame.event.get():
        if event.type == pygame.QUIT :
                en_cours = False    #fonction qui permet de ferme la page 
        if  event.type == pygame.MOUSEBUTTONDOWN and bouton.collidepoint(event.pos) : #dectecte si on a clique sur le bouton
                        print("clic !")
            
    pygame.draw.rect(fenetre,(255,0,0),bouton)  #emplacement couleur et affiche le bouton 
    pygame.display.flip()   #permet de voir le bouton rouge
        
    