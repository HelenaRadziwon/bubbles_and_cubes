import pygame

"""
MONSTERS
"""

class monsters:
    def __init__(self,x,y,life,damage):
        self.x=x
        self.y=y
        self.life=life
        self.damage=damage
        self.passable=False
        self.height=50
        self.width=50
        self.at=True
    def attack(self,di,spells,things,player):
        if self.at==True:
            spell=magic_spells(self.x,self.y+20,5,5,5)
            things.append(spell)
            spells.append(spell)
            self.at=False
        for s in spells:
           
            if di=="left" and s.x-player.x-player.width>=s.speed:
                s.x-=s.speed
                
            elif di=="left" and s.x-player.x-player.width<s.speed:
                s.x-=s.x-player.x-player.width
                if (s.y<=player.y<=s.y+s.height or s.y<=player.y+player.height<=s.y+s.height) or (player.y<=s.y<=player.y+player.height or player.y<=s.y+s.height<=player.y+player.height):
                    player.life-=self.damage
                    print("DAMAGE")
                spells.remove(s)
                things.remove(s)
                self.at=True
                
                    
                
            if di=="right"and player.x-s.x-s.width>=s.speed:
                s.x+=s.speed
                    
            elif di=="right" and player.x-s.x-s.width<s.speed:
                s.x+=player.x-s.x-s.width<s.speed
                if (s.y<=player.y<=s.y+s.height or s.y<=player.y+player.height<=s.y+s.height) or (player.y<=s.y<=player.y+player.height or player.y<=s.y+s.height<=player.y+player.height):
                    player.life-=self.damage
                    print("DAMAGE")
                spells.remove(s)
                things.remove(s)
                self.at=True
               

"""
MAGIC SPELLS
"""

class magic_spells:
    def __init__(self,x,y,width,height,damage):
        self.x=x
        self.y=y
        self.width=width
        self.height=height
        self.damage=damage
        self.speed=5
        self.passable=False
    
    
"""
BUBBLY CUBE
"""

class bubbly_cubes:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.width=20
        self.height=20
        self.adopted=False
        self.directionx="right"
        self.directiony="up"
        self.passable=False
    def following(self):
        if self.directionx=="right" and self.directiony=="up":
            self.x=420
            self.y=520
        if self.directionx=="left" and self.directiony=="up":
            self.x=555
            self.y=520
        if self.directionx=="left" and self.directiony=="down":
            self.x=555
            self.y=460
        if self.directionx=="right" and self.directiony=="down":
            self.x=420
            self.y=460
            
"""
PLAYERS 
"""
class players:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.height=50
        self.width=50
        self.speed=5
        self.hypothetical_x=0
        self.hypothetical_y=0
        self.life=100
    def crash_l(self,lst):
        #crash from the left
        for other in lst:
            if self.x+self.width==other.x and (other.y+other.height>=self.y>=other.y or other.y<=self.y+self.height<=other.y+other.height or self.y+self.height>=other.y>=self.y or self.y<=other.y+other.height<=self.y+self.height):
                print("player crashed from the left")
                return True
        return False
        
    def crash_r(self,lst):
        #crash from the right
        for other in lst:
            if self.x==other.x+other.width and (other.y+other.height>=self.y>=other.y or other.y<=self.y+self.height<=other.y+other.height or self.y+self.height>=other.y>=self.y or self.y<=other.y+other.height<=self.y+self.height):
                print("player crashed from the right")
                return True
        return False
        
    def crash_u(self,lst):
        #crash from up
        for other in lst:
            if self.y+self.height==other.y and (other.x<=self.x<=other.x+other.width or other.x<=self.x+self.width<=other.x+other.width or self.x<=other.x<=self.x+self.width or self.x<=other.x+other.width<=self.x+self.width):
                print("player crashed from up")
                return True
        return False
    def crash_d(self,lst):
        #crash from down
        for other in lst:
            if self.y==other.y+other.height and (other.x<=self.x<=other.x+other.width or other.x<=self.x+self.width<=other.x+other.width or self.x<=other.x<=self.x+self.width or self.x<=other.x+other.width<=self.x+self.width):
                print("player crashed from down")
                return True
        return False
    
    def close(self,other,step=15):
        if (0<=other.x-self.x-self.width<=step and (other.y-step<=self.y<=other.y+other.height+step or other.y-step<=self.y+self.height<=other.y+other.height+step)) or (0<=other.y-self.y-self.height<=step and (other.x-step<=self.x<=other.x+other.width+step or other.x-step<=self.x+self.width<=other.x+other.width+step)) or (0<=self.x-other.x-other.width<=step and (other.y-step<=self.y<=other.y+other.height+step or other.y-step<=self.y+self.height<=other.y+other.height+step)) or (0<=self.y-other.y-other.height<=step and (other.x-step<=self.x<=other.x+other.width+step or other.x-step<=self.x+self.width<=other.x+other.width+step)):
            return True
        
"""
GRASS
"""
class grasses:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.width=0
        self.height=0
        self.passable=True
        
"""
TREES
"""
class trees:
    def __init__(self,x,y,size=1):
        self.x=x
        self.y=y
        self.size=size
        self.width=11*4
        self.height=12*4
        self.passable=False
        self.access=True
    
"""
ROCKS
"""
class rocks:
    def __init__(self,x,y):
        self.x=x
        self.y=y
        self.width=30
        self.height=24
        self.passable=False
        self.size=3
        
        

        
"""
PRINTING FUNCTION 
"""

def word(screen,string,x,y,size=1,color=(255,255,255)):
    words=string.split()
    for word in words:
        lst=[let for let in word]
      
        for letter in lst:
            
            #printing letters
            if letter=="A":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(8*size),(15*size),4))
            
            if letter=="B":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y,15*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),15*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(3*size),3*size,12*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
            
            if letter=="C":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
            
            if letter=="D":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y,15*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),15*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(3*size),3*size,12*size))
            
            if letter=="E":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
            
            if letter=="F":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
          
            if letter=="G":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(18*size-3*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(11*size),3*size,7*size))
                pygame.draw.rect(screen,color,(x+(12*size),y+(8*size),10*size,3*size))
          
            if letter=="H":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
            
            if letter=="J":
                pygame.draw.rect(screen,color,(x+(3*size),y,15*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(12*size),3*size,3*size))
            
            if letter=="K":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),6*size,3*size))
                pygame.draw.rect(screen,color,(x+(6*size),y+(4*size),3*size,3*size))
                pygame.draw.rect(screen,color,(x+(6*size),y+(10*size),3*size,3*size))
                pygame.draw.rect(screen,color,(x+(9*size),y,3*size,4*size))
                pygame.draw.rect(screen,color,(x+(9*size),y+(14*size),3*size,4*size))
                   
            if letter=="L":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
            
            if letter=="M":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(7*size),y,3*size,18*size))
              
            if letter=="N":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
            
            if letter=="O" or letter=="0":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                
            if letter=="P":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,12*size))
                pygame.draw.rect(screen,color,(x,y+(9*size),18*size,3*size))
                
            if letter=="Q":
                pass
            
            if letter=="R":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,8*size))
                pygame.draw.rect(screen,color,(x,y+(8*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(12*size),y+(8*size),3*size,7*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(14*size),3*size,5*size))
              
            if letter=="S":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(7*size),3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
            
            if letter=="T":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x+(7*size),y,3*size,18*size))
            
            if letter=="U":
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
            
            if letter=="V":
                pygame.draw.rect(screen,color,(x,y,3*size,15*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,15*size))
                pygame.draw.rect(screen,color,(x+(3*size),y+(15*size),3*size,2*size))
                pygame.draw.rect(screen,color,(x+(12*size),y+(15*size),3*size,2*size))
                pygame.draw.rect(screen,color,(x+(5*size),y+(17*size),7*size,2*size))
            
            if letter=="W":
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(7*size),y+(3*size),3*size,15*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
            
            if letter=="X":
                pass
            
            if letter=="Y":
                pygame.draw.rect(screen,color,(x,y,3*size,4*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,4*size))
                pygame.draw.rect(screen,color,(x+(3*size),y+(4*size),3*size,3*size))
                pygame.draw.rect(screen,color,(x+(12*size),y+(4*size),3*size,3*size))
                pygame.draw.rect(screen,color,(x+(6*size),y+(7*size),6*size,3*size))
                pygame.draw.rect(screen,color,(x+(8*size),y+(7*size),3*size,10*size))
                
            if letter=="Z":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,7*size))
                pygame.draw.rect(screen,color,(x,y+(12*size),3*size,5*size))
                pygame.draw.rect(screen,color,(x+(9*size),y+(6*size),9*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(9*size),9*size,3*size))
        
        
            #printing numbers
            if letter=="1" or letter=="I":
                pygame.draw.rect(screen,color,(x+(7*size),y,3*size,18*size))
              
            if letter=="2":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
          
            if letter=="3":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
          
            if letter=="4":
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y,3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(7*size),15*size,3*size))
              
            if letter=="5":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,8*size))
                pygame.draw.rect(screen,color,(x,y+(8*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(8*size),3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
          
            if letter=="6":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(8*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y+(8*size),3*size,10*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
              
            if letter=="7":
                pygame.draw.rect(screen,color,(x+(3*size),y,15*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
          
            if letter=="8":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,18*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(8*size),(15*size),3))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
              
            if letter=="9":
                pygame.draw.rect(screen,color,(x,y,18*size,3*size))
                pygame.draw.rect(screen,color,(x,y,3*size,8*size))
                pygame.draw.rect(screen,color,(x,y+(8*size),18*size,3*size))
                pygame.draw.rect(screen,color,(x+(15*size),y,3*size,18*size))
                pygame.draw.rect(screen,color,(x,y+(15*size),18*size,3*size))
              
              
          
            x+=30*size
        x+=20*size
    return x-(50*size)+(18*size)
        

            

                    

