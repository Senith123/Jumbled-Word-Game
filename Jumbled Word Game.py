from tkinter import*
from tkinter import messagebox
screen = Tk()
screen.geometry("500x500")
screen.title("sample")
screen.config(background = 'saddle brown')
count = 0
score = 0
answers=["apple","mango","banana",'achieve','kolkata','evening','servant','receiver','london','ferrari','hollow','horror','master','morning','bottle','pen','router','copy','narrow','wide','dive','love','block','right','simple','deaf','single','knight','hope']
words=['plpea','gnoma','annaba','hveeica','lkaatko','egvnine','aestnrv','iceever','lndono','rrreifa','wllhoo','oohrrr','rtemsa','nnrgimo','lttobe','enp','ourrte','ypco','rraonw','wdie','ievd','elov','klboc','ightr','plmsie','dfea','glneis','ghtkni','opeh']
def check_answer():
    global answers
    global words
    global count
    global score
    user_answer = title3.get()
    if user_answer == answers[count]:
        messagebox.showinfo("Congratulations!", "You Have Guessed The Word Correctly!")
        score = score + 1
    else:
        messagebox.showinfo("You Are Wrong", "You Have Gussed The Word Incorrectly.")
    if count < len(answers)-1:
        count = count + 1
    else: 
                messagebox.showinfo("All Done!", f'You Have Finished The Game! You Scored {score} points!')
                screen.quit()
    title2.config(text = words[count])
    title3.delete(0, END)
    title4.config(text = f'Score : {score}')
def reset():
    global score
    global count
    count = 0
    score = 0
    title2.config(text = words[count])
    title3.delete(0, END)
    title4.config(text = f'Score : {score}')
title1 = Label(screen, text = "Jumbled Words Game", bg = "saddle brown", fg = "sandy brown", font = ("times", 37, "bold"))
title1.place(x = 10, y = 60)
title2 = Label(screen, text = words[count], bg = "sienna3", fg = "sandybrown", font = ("times", 30, "bold"))
title2.place(x = 195, y = 160)
title3 = Entry(screen, bd = 5, bg = "sienna3", fg = "sandy brown", width = 20, font = ("times", 25, "bold"))
title3.place(x = 65, y = 250)
check = Button (screen, text = "Check", bg = "DarkOrange4", fg = "sandy brown", font = ("times", 20, "bold"), command = check_answer)
check.place(x = 195, y = 330)
reset = Button (screen, text = "Reset", bg = "DarkOrange4", fg = "sandy brown", font = ("times", 20, "bold"), command = reset)
reset.place(x = 200, y = 400)
title4 = Label(screen, text = "Score : ", bg = "saddle brown", fg = "sandybrown", font = ("times", 20, "bold"))
title4.place(x = 200, y = 20)
screen.mainloop()
