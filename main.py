import requests,random,html
from tkinter import *
THEME_COLOR = "#375362"
question=answer=data=""
scr=0
def refresh():
    global data
    response=requests.get(url="https://opentdb.com/api.php?amount=10&category=9&type=boolean")
    data=response.json()
def check(pressed):
    global answer,scr
    if pressed==answer:
        scr+=1
        canvas.config(bg="green")
        score.config(text=f"Score :- {scr}")
    else :
        canvas.config(bg="red")
    window.after(500,generate_question)
def generate_question():
    global question,answer,data
    canvas.config(bg="white")
    index=random.randint(0,9)
    question=html.unescape(data["results"][index]["question"])
    print(question)
    answer=eval(data["results"][index]["correct_answer"])
    canvas.itemconfig(questiontxt,text=question)
window=Tk()
window.title("QUIZ GAME")
window.config(padx=50,pady=50,background=THEME_COLOR)
canvas=Canvas(width=300,height=350,background="white")
questiontxt=canvas.create_text(150,175,text="Hello...!",fill=THEME_COLOR,font=("Arial",15,"italic"),width=250)
canvas.grid(row=1,column=0,columnspan=3)
score=Label(text=f"Score :- {scr}",font=("Arial",15,"bold"),bg=THEME_COLOR,fg="white")
score.grid(row=0,column=2,pady=20,sticky="e")
right_img=PhotoImage(file="true.png")
right=Button(image=right_img,command=lambda:check(True))
right.grid(row=2,column=0,pady=35)
wrong_img=PhotoImage(file="false.png")
wrong=Button(image=wrong_img,command=lambda:check(False))
wrong.grid(row=2,column=2,pady=35)
refresh()
window.mainloop()