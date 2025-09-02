import turtle
import pandas as pd

screen=turtle.Screen()
screen.title("States_Guessing_Game")
image="blank_states_img.gif"
screen.addshape(image)
turtle.shape(image)




data = pd.read_csv("50_states.csv")
all_states =data.state.to_list()
guessed_state=[]

while len(guessed_state)<50:
    answer_state=screen.textinput(title=f"{len(guessed_state)}/50 state is guessed",prompt="which state is this ??").title()
    if answer_state=="Exit":
         missing_state=[]
         for state in all_states:
             if state not in guessed_state:
                 missing_state.append(state)
         new_data=pd.DataFrame(missing_state)
         new_data.to_csv("Missed state")
         break
    if answer_state in all_states:
        guessed_state.append(answer_state)
        t=turtle.Turtle()
        t.hideturtle()
        t.penup()
        state_data = data[data.state == answer_state]
        t.goto(state_data.x.item(),state_data.y.item())
        t.write(answer_state)



