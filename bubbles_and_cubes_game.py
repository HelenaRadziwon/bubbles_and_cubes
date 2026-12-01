import pygame
import sys
import random
import bubbles_and_cubes_classes

#initialize pygame
pygame.init()

#setting up the screen
screen_width=1000
screen_height=800

screen=pygame.display.set_mode((screen_width,screen_height))

pygame.display.set_caption("Bubbles and cubes")

#set the frame rate

clock = pygame.time.Clock()
things=[]

"""
MAGIC SPELLS
"""
spells=[]

"""
BUBBLY CUBE
"""     
bubbly_cube=bubbles_and_cubes_classes.bubbly_cubes(100,500)
things.append(bubbly_cube)

"""
MONSTERS
"""

monster1=bubbles_and_cubes_classes.monsters(50,50,50,25)
things.append(monster1)
monster1_distance=False

"""
PLAYERS 
"""

player=bubbles_and_cubes_classes.players(475,475)
player_direction="right"
hyp_counter_r=0
hyp_counter_l=0
hyp_counter_d=0
hyp_counter_u=0
player_color_change_counter=0
player_color_change=0

"""
GRASS
"""

grass1=bubbles_and_cubes_classes.grasses(590, 378)
grass2=bubbles_and_cubes_classes.grasses(225, 367)
grass3=bubbles_and_cubes_classes.grasses(446, 992)
grass4=bubbles_and_cubes_classes.grasses(905, 468)
grass5=bubbles_and_cubes_classes.grasses(830, 708)
grass6=bubbles_and_cubes_classes.grasses(-29, 408)
grass7=bubbles_and_cubes_classes.grasses(988, -46)
grass8=bubbles_and_cubes_classes.grasses(785, 659)
grass9=bubbles_and_cubes_classes.grasses(980, 40)
grass10=bubbles_and_cubes_classes.grasses(212, 289)
grass11=bubbles_and_cubes_classes.grasses(1093, 1069)
grass12=bubbles_and_cubes_classes.grasses(548, 486)
grass13=bubbles_and_cubes_classes.grasses(109, 1024)
grass14=bubbles_and_cubes_classes.grasses(-22, -80)
grass15=bubbles_and_cubes_classes.grasses(509, 341)
grass16=bubbles_and_cubes_classes.grasses(16, -9)
grass17=bubbles_and_cubes_classes.grasses(643, 830)
grass18=bubbles_and_cubes_classes.grasses(430, 247)
grass19=bubbles_and_cubes_classes.grasses(551, 544)
grass20=bubbles_and_cubes_classes.grasses(869, 317)
    
things.append(grass1)
things.append(grass2)
things.append(grass3)
things.append(grass4)
things.append(grass5)
things.append(grass6)
things.append(grass7)
things.append(grass8)
things.append(grass9)
things.append(grass10)
things.append(grass11)
things.append(grass12)
things.append(grass13)
things.append(grass14)
things.append(grass15)
things.append(grass16)
things.append(grass17)
things.append(grass18)
things.append(grass19)
things.append(grass20)

grasses=[grass1,grass2,grass3,grass4,grass5,grass6,grass7,grass8,grass9,grass10,grass11,grass12,grass13,grass14,grass15,grass16,grass17,grass18,grass19,grass20]
        


"""
TREES
"""
      
tree1=bubbles_and_cubes_classes.trees(796, 225)
tree2=bubbles_and_cubes_classes.trees(923, 189)
tree3=bubbles_and_cubes_classes.trees(399, 527)
tree4=bubbles_and_cubes_classes.trees(630, 374)
tree5=bubbles_and_cubes_classes.trees(181, 115)
tree6=bubbles_and_cubes_classes.trees(270, 661)
tree7=bubbles_and_cubes_classes.trees(490, -74)
tree8=bubbles_and_cubes_classes.trees(424, 346)
tree9=bubbles_and_cubes_classes.trees(857, 535)
tree10=bubbles_and_cubes_classes.trees(379, 561)

things.append(tree1)
things.append(tree2)
things.append(tree3)
things.append(tree4)
things.append(tree5)
things.append(tree6)
things.append(tree7)
things.append(tree8)
things.append(tree9)
things.append(tree10)

trees=[tree1,tree2,tree3,tree4,tree5,tree6,tree7,tree8,tree9,tree10]



"""
ROCKS
"""

"""
DO SOMETHING WITH THIS, IT CAN'T STAY HERE
"""
rock1=bubbles_and_cubes_classes.rocks(527,398)
rock2=bubbles_and_cubes_classes.rocks(482,55)
rock3=bubbles_and_cubes_classes.rocks(126,128)
rock4=bubbles_and_cubes_classes.rocks(-9,6)
rock5=bubbles_and_cubes_classes.rocks(538,753)
rock6=bubbles_and_cubes_classes.rocks(454,336)
rock7=bubbles_and_cubes_classes.rocks(874,1058)
rock8=bubbles_and_cubes_classes.rocks(733,316)
rock9=bubbles_and_cubes_classes.rocks(665,732)
rock10=bubbles_and_cubes_classes.rocks(110,-94)
things.append(rock1)
things.append(rock2)
things.append(rock3)
things.append(rock4)
things.append(rock5)
things.append(rock6)
things.append(rock7)
things.append(rock8)
things.append(rock9)
things.append(rock10)
rocks=[rock1,rock2,rock3,rock4,rock5,rock6,rock7,rock8,rock9,rock10]

equipment=False
STOP=False
eq={}
key_counter=0
color_switching=True
key_counter1=0
key_counter3=0

   
'''
OPENING THE SAVES
'''
file=open("bubbles_and_cubes_saves.txt","r")
for line in file.read().split("\n"):
    if line.split()[0]=="x":
        player.hypothetical_x=int(line.split()[1])
        for thing in things:
            thing.x-=int(line.split()[1])
    if line.split()[0]=="y":
        player.hypothetical_y=int(line.split()[1])
        for thing in things:
            thing.y-=int(line.split()[1])
    if line.split()[0]=="eq":
        for elem in line.split()[1].split(","):
            eq[f"{elem.split(":")[0]}"]=int(elem.split(":")[1])
    if line.split()[0]=="b":
        bubbly_cube.adopted=True
    if line.split()[0]=="life":
        player.life=int(line.split()[1])
        
    
    
        
"""
MAIN LOOP
"""

  
while True:
    for event in pygame.event.get():
        if event.type==pygame.QUIT:
            pygame.quit()
            sys.exit()
    keys=pygame.key.get_pressed()
    
    #fill the creen with black   
    screen.fill((48,68,92))
    
        
                         
        
    
    """
    PLAYER MOVING
    """
    
    if not STOP:
        if keys[pygame.K_RIGHT] and not player.crash_l([anything for anything in things if not anything.passable]):
            player_direction="right"
            bubbly_cube.directionx="right"
            for thing in things:
                if thing.x-player.x-player.width<=player.speed and (thing.y+player.height>=player.y>=thing.y or thing.y<=player.y+player.height<=thing.y+thing.height or player.y+player.height>=thing.y>=player.y or player.y<=thing.y+thing.height<=player.y+player.height) and player.x+player.width<thing.x:
                    if hyp_counter_r==0:
                        player.hypothetical_x+=thing.x-player.x-player.width
                        hyp_counter_r=1 
                    thing.x-=thing.x-player.x-player.width
                
                else:
                    thing.x-=player.speed
                    
                    if hyp_counter_r==0:
                        player.hypothetical_x+=player.speed
                        hyp_counter_r=1
            hyp_counter_r=0
        if keys[pygame.K_LEFT] and not player.crash_r([anything for anything in things if not anything.passable]):
            player_direction="left"
            bubbly_cube.directionx="left"
            for thing in things:
                if player.x-thing.x-thing.width<=player.speed and (thing.y+player.height>=player.y>=thing.y or thing.y<=player.y+player.height<=thing.y+thing.height or player.y+player.height>=thing.y>=player.y or player.y<=thing.y+thing.height<=player.y+player.height) and thing.x+thing.width<player.x:
                    if hyp_counter_l==0:
                        player.hypothetical_x-=player.x-thing.x-thing.width
                        hyp_counter_l=1
                    thing.x+=player.x-thing.x-thing.width
                    
                else:
                    thing.x+=player.speed
                    
                    if hyp_counter_l==0:
                        player.hypothetical_x-=player.speed
                        hyp_counter_l=1
            hyp_counter_l=0
        if keys[pygame.K_UP] and not player.crash_d([anything for anything in things if not anything.passable]):
            bubbly_cube.directiony="up"
            for thing in things:
                if player.y-thing.y-thing.height<=player.speed and (thing.x<=player.x<=thing.x+thing.width or thing.x<=player.x+player.width<=thing.x+thing.width or player.x<=thing.x<=player.x+player.width or player.x<=thing.x+thing.width<=player.x+player.width) and player.y>thing.y+thing.height:
                    if hyp_counter_u==0:
                        player.hypothetical_y-=player.y-thing.y-thing.height
                        hyp_counter_u=1
                    thing.y+=player.y-thing.y-thing.height
                    
                else:
                    thing.y+=player.speed
                    
                    if hyp_counter_u==0:
                        player.hypothetical_y-=player.speed
                        hyp_counter_u=1
            hyp_counter_u=0
        if keys[pygame.K_DOWN] and not player.crash_u([anything for anything in things if not anything.passable]):
            bubbly_cube.directiony="down"
            for thing in things:
                if thing.y-player.y-player.height<=player.speed and (thing.x<=player.x<=thing.x+thing.width or thing.x<=player.x+player.width<=thing.x+thing.width or player.x<=thing.x<=player.x+player.width or player.x<=thing.x+thing.width<=player.x+player.width) and thing.y>player.y+player.height:
                    if hyp_counter_d==0:
                        player.hypothetical_y+=thing.y-player.y-player.height
                        hyp_counter_d=1
                    thing.y-=thing.y-player.y-player.height
                    
                else:
                    thing.y-=player.speed
                    
                    if hyp_counter_d==0:
                        player.hypothetical_y+=player.speed
                        hyp_counter_d=1
            hyp_counter_d=0
        print(player.hypothetical_x)
        print(player.hypothetical_y)
        print(f"{hyp_counter_r},{hyp_counter_l},{hyp_counter_d},{hyp_counter_u}")
        
        
    
    """
    DRAWING
    """

    #drawing the bubbly_cube
    pygame.draw.rect(screen,(240,27,176),(bubbly_cube.x,bubbly_cube.y,bubbly_cube.width,bubbly_cube.height))
    if bubbly_cube.directionx=="right" and bubbly_cube.directiony=="up":
        #drawing the right eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+12,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+13,bubbly_cube.y+4,3,3))
        #drawing left eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+5,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+6,bubbly_cube.y+4,3,3))
        #drawing middle eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+8,bubbly_cube.y+10,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+9,bubbly_cube.y+10,3,3))
    if bubbly_cube.directionx=="left" and bubbly_cube.directiony=="up":
        #drawing the right eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+11,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+11,bubbly_cube.y+4,3,3))
        #drawing left eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+4,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+4,bubbly_cube.y+4,3,3))
        #drawing middle eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+7,bubbly_cube.y+10,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+7,bubbly_cube.y+10,3,3))
    if bubbly_cube.directionx=="right" and bubbly_cube.directiony=="down":
        #drawing the right eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+12,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+13,bubbly_cube.y+5,3,3))
        #drawing left eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+5,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+6,bubbly_cube.y+5,3,3))
        #drawing middle eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+8,bubbly_cube.y+10,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+9,bubbly_cube.y+11,3,3))
    if bubbly_cube.directionx=="left" and bubbly_cube.directiony=="down":
        #drawing the right eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+11,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+11,bubbly_cube.y+5,3,3))
        #drawing left eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+4,bubbly_cube.y+4,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+4,bubbly_cube.y+5,3,3))
        #drawing middle eye
        pygame.draw.rect(screen,(255,255,255),(bubbly_cube.x+7,bubbly_cube.y+10,4,4))
        pygame.draw.rect(screen,(0,0,0),(bubbly_cube.x+7,bubbly_cube.y+11,3,3))
    
    
    #drawing patch
    pygame.draw.rect(screen,(153,17,112),(bubbly_cube.x,bubbly_cube.y+15,4,5))
    pygame.draw.rect(screen,(153,17,112),(bubbly_cube.x+4,bubbly_cube.y+16,3,4))
    #drawing patch
    pygame.draw.rect(screen,(153,17,112),(bubbly_cube.x+17,bubbly_cube.y+10,3,2))
    pygame.draw.rect(screen,(153,17,112),(bubbly_cube.x+16,bubbly_cube.y+12,4,4))
    pygame.draw.rect(screen,(153,17,112),(bubbly_cube.x+17,bubbly_cube.y+16,3,1))
    
    
    
    #drawing the player
    if player_color_change==0:
        player_colour=(47,140,166)
    elif player_color_change==1:
        player_colour=(255,255,255)
    elif player_color_change==2:
        player_colour=(255,0,0)
    pygame.draw.rect(screen,player_colour,(player.x,player.y,player.width,player.height))
    if player_direction=="right":
        #left eye
        pygame.draw.rect(screen,(255,255,255),(player.x+25,player.y+5,7,10))
        pygame.draw.rect(screen,(0,0,0),(player.x+25,player.y+10,7,5))
        #right eye
        pygame.draw.rect(screen,(255,255,255),(player.x+35,player.y+5,7,10))
        pygame.draw.rect(screen,(0,0,0),(player.x+35,player.y+10,7,5))
    if player_direction=="left":
        #left eye
        pygame.draw.rect(screen,(255,255,255),(player.x+8,player.y+5,7,10))
        pygame.draw.rect(screen,(0,0,0),(player.x+8,player.y+10,7,5))
        #right eye
        pygame.draw.rect(screen,(255,255,255),(player.x+18,player.y+5,7,10))
        pygame.draw.rect(screen,(0,0,0),(player.x+18,player.y+10,7,5))
    if player.life<100:
        pygame.draw.rect(screen,(255,255,255),(player.x,player.y-10,player.life//2,5))

    
    
    
    
    
    
    #drawing monsters
    
    #drawing monster1
    pygame.draw.rect(screen,(0,0,0),(monster1.x,monster1.y,50,50))
    #left eye
    pygame.draw.rect(screen,(255,255,255),(monster1.x+8,monster1.y+5,7,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+8,monster1.y+10,7,5))
    #right eye
    pygame.draw.rect(screen,(255,255,255),(monster1.x+18,monster1.y+5,7,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+18,monster1.y+10,7,5))
    #horns
    pygame.draw.rect(screen,(255,0,0),(monster1.x,monster1.y-15,5,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+5,monster1.y-10,5,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+10,monster1.y-5,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+20,monster1.y-5,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+25,monster1.y-10,5,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+30,monster1.y-15,5,10))
    #patterns
    pygame.draw.rect(screen,(255,0,0),(monster1.x,monster1.y+30,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+5,monster1.y+35,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+10,monster1.y+40,5,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+15,monster1.y+35,5,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+20,monster1.y+30,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+15,monster1.y+25,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+10,monster1.y+20,5,5))
    
    pygame.draw.rect(screen,(255,0,0),(monster1.x+30,monster1.y+15,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+35,monster1.y+20,5,10))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+40,monster1.y+25,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+45,monster1.y+20,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+30,monster1.y+30,5,5))
    pygame.draw.rect(screen,(255,0,0),(monster1.x+35,monster1.y+35,10,5))
    
    
            
    
    
    
    
        
    
    
    #drawing rocks
    for rock in rocks:
        pygame.draw.rect(screen,(0,0,0),(rock.x+2*rock.size,rock.y,6*rock.size,1*rock.size))
        pygame.draw.rect(screen,(0,0,0),(rock.x+1*rock.size,rock.y+1*rock.size,7*rock.size,1*rock.size))
        pygame.draw.rect(screen,(0,0,0),(rock.x+1*rock.size,rock.y+2*rock.size,8*rock.size,1*rock.size))
        pygame.draw.rect(screen,(0,0,0),(rock.x,rock.y+3*rock.size,9*rock.size,1*rock.size))
        pygame.draw.rect(screen,(0,0,0),(rock.x,rock.y+4*rock.size,10*rock.size,4*rock.size))
        
    #drawing grass
    grass_color=(36,52,69)
    grass_size=4
    for grass in grasses:
        pygame.draw.rect(screen,grass_color,(grass.x+4*grass_size,grass.y,1*grass_size,1*grass_size))
        pygame.draw.rect(screen,grass_color,(grass.x,grass.y+1*grass_size,1*grass_size,1*grass_size))
        pygame.draw.rect(screen,grass_color,(grass.x+3*grass_size,grass.y+1*grass_size,1*grass_size,1*grass_size))
        pygame.draw.rect(screen,grass_color,(grass.x+1*grass_size,grass.y+2*grass_size,1*grass_size,1*grass_size))
        pygame.draw.rect(screen,grass_color,(grass.x+3*grass_size,grass.y+2*grass_size,1*grass_size,1*grass_size))
        pygame.draw.rect(screen,grass_color,(grass.x+1*grass_size,grass.y+3*grass_size,1*grass_size,1*grass_size))
    
    #drawing trees
    tree_color=(61,99,105)
    for tree in trees:
        tree.size=4
        pygame.draw.rect(screen,tree_color,(tree.x+4*tree.size,tree.y,3*tree.size,2*tree.size))
        pygame.draw.rect(screen,tree_color,(tree.x+3*tree.size,tree.y+2*tree.size,5*tree.size,2*tree.size))
        pygame.draw.rect(screen,tree_color,(tree.x+2*tree.size,tree.y+4*tree.size,7*tree.size,2*tree.size))
        pygame.draw.rect(screen,tree_color,(tree.x+1*tree.size,tree.y+6*tree.size,9*tree.size,2*tree.size))
        pygame.draw.rect(screen,tree_color,(tree.x,tree.y+8*tree.size,11*tree.size,2*tree.size))
        pygame.draw.rect(screen,(36,52,69),(tree.x+4*tree.size,tree.y+10*tree.size,3*tree.size,2*tree.size))
    
    '''
    #drawing bushes
    for bush in bushes:
        #exterior
        pygame.draw.rect(screen,(69,26,153),(bush.x,bush.y+8,2,6))
        pygame.draw.rect(screen,(69,26,153),(bush.x+2,bush.y+6,4,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+6,bush.y+4,2,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+8,bush.y+2,2,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+10,bush.y,8,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+18,bush.y+2,2,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+20,bush.y+4,2,4))
        pygame.draw.rect(screen,(69,26,153),(bush.x+22,bush.y+8,2,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+24,bush.y+10,2,4))
        pygame.draw.rect(screen,(69,26,153),(bush.x+22,bush.y+14,2,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+16,bush.y+16,6,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+8,bush.y+18,8,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+6,bush.y+16,2,2))
        pygame.draw.rect(screen,(69,26,153),(bush.x+2,bush.y+14,4,2))
        #interior
        pygame.draw.rect(screen,(101,67,191),(bush.x+2,bush.y+8,4,6))
        pygame.draw.rect(screen,(101,67,191),(bush.x+6,bush.y+6,2,10))
        pygame.draw.rect(screen,(101,67,191),(bush.x+8,bush.y+4,2,14))
        pygame.draw.rect(screen,(101,67,191),(bush.x+10,bush.y+2,6,16))
        pygame.draw.rect(screen,(101,67,191),(bush.x+16,bush.y+2,2,14))
        pygame.draw.rect(screen,(101,67,191),(bush.x+18,bush.y+4,2,12))
        pygame.draw.rect(screen,(101,67,191),(bush.x+20,bush.y+8,2,8))
        pygame.draw.rect(screen,(101,67,191),(bush.x+22,bush.y+10,2,4))
        #berries
        berry_color=(153,217,234)
        pygame.draw.rect(screen,berry_color,(bush.x+4,bush.y+10,2,2))
        pygame.draw.rect(screen,berry_color,(bush.x+8,bush.y+13,2,2))
        pygame.draw.rect(screen,berry_color,(bush.x+11,bush.y+9,2,2))
        pygame.draw.rect(screen,berry_color,(bush.x+10,bush.y+4,2,2))
        pygame.draw.rect(screen,berry_color,(bush.x+14,bush.y+4,2,2))
        pygame.draw.rect(screen,berry_color,(bush.x+14,bush.y+12,2,2))
        pygame.draw.rect(screen,berry_color,(bush.x+18,bush.y+8,2,2))
    '''
        
    
    #attack
    if spells:
        for sp in spells:
            pygame.draw.rect(screen,(255,0,0),(sp.x,sp.y,15,15))
            print("drawing") 
            print(f"{sp.x},{sp.y}")
        
    
    
    if keys[pygame.K_e]:
        if key_counter==0:
            if equipment:
                equipment=False
                STOP=False
                color_switching=True
            else:
                equipment=True
        key_counter+=1
        if key_counter==5:
            key_counter=0
        
            
    
        
        
    if equipment==True:
        STOP=True
        space=0
        if color_switching:
            color=0
        lst=sorted(eq.items(), key= lambda item:item[0])
        if keys[pygame.K_UP] and key_counter1==0:
            color-=1
            color_switching=False
            if color<0:
                color=len(lst)-1
        if keys[pygame.K_DOWN] and key_counter1==0:
            color+=1
            color_switching=False
            if color>len(lst)-1:
                color=0
        key_counter1+=1
        if key_counter1==3:
            key_counter1=0
        pygame.draw.rect(screen,(255,255,255),(100,100,800,600))
        pygame.draw.rect(screen,(0,0,0),(120,120,760,560))
        
        for something in lst:
            if lst.index(something)==color:
                bubbles_and_cubes_classes.word(f"{something[0].upper()} {something[1]}",150,150+space,1, (255,0,0))
            else:
                bubbles_and_cubes_classes.word(f"{something[0].upper()} {something[1]}",150,150+space,1, (255,255,255))                
            space+=50
            if keys[pygame.K_RETURN] and key_counter3==0:
                if lst.index(something)==color:
                    eq[something[0]]-=1
                    if eq[something[0]]==0:
                        eq.pop(something[0])
            key_counter3+=1
            if key_counter3==3:
                key_counter3=0
                    
    for tree in trees:
        if player.close(tree):
            starting_point1=(screen_width/2)-(bubbles_and_cubes_classes.word(screen,"COLLECT STICKS",0,-40,1)/2)
            if tree.access:
                bubbles_and_cubes_classes.word(screen,"COLLECT STICKS",starting_point1,700)
            if keys[pygame.K_RETURN] and tree.access:
                if "sticks" in eq:
                    eq["sticks"]+=1
                else:
                    eq["sticks"]=1
                tree.access=False
                
            
        
    if bubbly_cube.adopted:
        bubbly_cube.following()
    
    #bubbly cube adopting
    if player.close(bubbly_cube) and not bubbly_cube.adopted:
        starting_point=(screen_width/2)-(bubbles_and_cubes_classes.word(screen,"APPROACH MYSTERIOUS CUBE",0,-40,1)/2)
        bubbles_and_cubes_classes.word(screen,"APPROACH MYSTERIOUS CUBE",starting_point,700)
        if keys[pygame.K_RETURN]:
            bubbly_cube.adopted=True
            things.remove(bubbly_cube)
            
            
    if not STOP:
        if player.close(monster1,100):
            starting_point=(screen_width/2)-(bubbles_and_cubes_classes.word(screen,"MONSTROUS CREATURE ON YOUR PATH",0,-40,1)/2)
            bubbles_and_cubes_classes.word(screen,"MONSTROUS CREATURE ON YOUR PATH",starting_point,700)
            monster1_distance=True
        if monster1_distance==True and (monster1.y<=player.y<=monster1.y+monster1.height or monster1.y<=player.y+player.height<=monster1.y+monster1.height):
            if player.x>monster1.x+monster1.width:
                monster1.attack("right",spells,things,player)
            elif monster1.x>player.x+player.width:
                monster1.attack("left",spells,things,player)
            
    if player.life<=0:
        STOP=True
        starting_point=(screen_width/2)-(bubbles_and_cubes_classes.word(screen,"YOU DIED",0,-40,2)/2)
        bubbles_and_cubes_classes.word(screen,"YOU DIED",starting_point,700,2)
        player_color_change=1
        if player_color_change_counter>1:
            player_color_change=2
        if player_color_change_counter>40:
            player_color_change=2
        player_color_change_counter+=1
        if keys[pygame.K_RETURN]:
            player.life=100
            STOP=False
            player_color_change_counter=0
            player_color_change=0
            for thing in things:
                thing.x+=player.hypothetical_x
                thing.y+=player.hypothetical_y
            player.hypothetical_x=0
            player.hypothetical_y=0
            
            

        
        
                
                    
                    
                    
                    
                    
                
            
        
    """  
    SAVING INTO THE TEXT FILE     
    """    
    
    file2=open("bubbles_and_cubes_saves.txt","w")
    file2.write(f"x {player.hypothetical_x}\n")
    file2.write(f"y {player.hypothetical_y}")
    if eq:
        file2.write("\neq ")
    for elem in eq.keys():
        if list(eq.keys()).index(elem)==len(list(eq.keys()))-1:
            file2.write(f"{elem}:{eq[elem]}")
        else:
            file2.write(f"{elem}:{eq[elem]},")
    if bubbly_cube.adopted:
        file2.write("\nb")
    if player.life<=100 and player.life>0:
        file2.write("\n")
        file2.write(f"life {player.life}")
    else:
        file2.write("\n")
        file2.write("life 100")
        
        
        
    
    
    
    
    #update the display
    pygame.display.flip()
    #cap the frame at every 60 s
    clock.tick(30)
