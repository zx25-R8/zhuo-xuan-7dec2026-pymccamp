# AT THE END OF LESSON, COPY YOUR CODE FROM MINECRAFT HERE.
# THIS IS SO THAT YOU HAVE A RECORD OF YOUR CODE FROM MINECRAFT CODE BUILDER
################# Function Section #############################


################## On Chat Commands Section #####################
def Teleport():
    agent.teleport_to_player() 

player.on_chat("come", Teleport)

def Forward(steps):
    agent.move(FORWARD,steps)

player.on_chat("fw", Forward)

def left():
    agent.turn(LEFT)

player.on_chat("L", left)

def Right():
    agent.turn(RIGHT)

player.on_chat("R", Right)

def backwards(steps):
    agent.move( BACK,steps)

player.on_chat("B", backwards)

def up(steps):
    agent.move(UP,steps)

player.on_chat("U", up)

def down(steps):
    agent.move(DOWN,steps)

player.on_chat("D", down)

def MoveSteps():
    agent.move(FORWARD, 4)
    agent.move(LEFT, 4)
    agent.move(FORWARD, 3)
    agent.move(UP, 1)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,3)
    agent.move(DOWN,1)
    agent.move(FORWARD,1)
    agent.move(DOWN,1)
    agent.move(FORWARD,1)
    agent.move(DOWN,1)
     
player.on_chat("R35", MoveSteps)

def Moving():
    agent.move(UP,1)
    agent.turn(RIGHT)
    agent.turn(RIGHT)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,1)
    agent.move(UP,1)
    agent.move(FORWARD,3)
    agent.move(DOWN,1)

player.on_chat("nissan", Moving)
        


