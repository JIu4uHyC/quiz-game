from quiz import Quiz
import tkinter as tk
import random
window = tk.Tk()
window.title("---Квиз---")
window.geometry("1000x600")
game = Quiz()
random.shuffle(game.questionsList)
# после назначения объекта начинаем создавать текстовые поля тинкера
headerLabel = tk.Label(window, text=f"Вопрос {game.currentQuest+1} из {game.questNumber} | Счёт: 0", font=("Arial", 25), background="gray")
headerLabel.pack(pady=10)

resultLabel = tk.Label(window, text="", font=("Arial", 30))
questionLabel = tk.Label(window, text=game.getCurrQuestion()["text"], font=("Arial", 20), wraplength=400, background="black", fg="white")
questionLabel.pack(pady=20)
# вызываем 4 кнопочки
buttons = []
for i in range(4):
    btn = tk.Button(window, text=game.getCurrQuestion()["options"][i], width=30, height=1,
                    font=("Arial", 15), command=lambda i=i: onAnsButtonPress(i))
    btn.pack(pady=5)
    buttons.append(btn)
# функция на обновление инфы на текстовых блоках тинкера
def updateTheScreen():
    headerLabel.config(text=f"Вопрос: {game.currentQuest+1} из {game.questNumber} | Счёт: {game.playerPoints}")
    questionLabel.config(text=game.getCurrQuestion()["text"])
    for i in range(4):
        buttons[i].config(text=game.getCurrQuestion()["options"][i])
# функция , что делать при рестарте 
def onRestart():
    game.restart()
    resultLabel.config(text="", background=window.cget("bg"))
    restartButton.pack_forget()
    questionLabel.pack(pady=20)
    for btn in buttons:
        btn.pack(pady=5)
        btn.config(state="normal")
    updateTheScreen()
    exitButton.pack_forget()
    exitButton.pack(anchor="s")
#сама кнопка рестарта
restartButton = tk.Button(window, text="Начать снова?", font=("Arial", 20), command=onRestart, background="orange")
#функция , что вызывается при нажатии и она уже обращается к кнопке в массиве кнопок чтобы сначала их выключиь, а потом проверить ответ черех индекс кнопкии
def onAnsButtonPress(index):
    for btn in buttons:
        btn.config(state="disabled")

    if game.checkAnswer(index):
        resultLabel.config(text="Верно!", background="lime")
    else:
        correct = game.getCurrQuestion()["options"][game.getCurrQuestion()["answer"]]
        resultLabel.config(background="red", text=f"Правильный ответ: {correct}")
    resultLabel.pack(anchor="s")

    window.after(500, nextStep)
# разбиение на 2 куска ибо я чет тупанул и не придумал как еще задержку выполнить норманльн(простите)
def nextStep():
    game.goToNextQuest()

    if game.isFinishedYet():
        exitButton.pack_forget()
        resultLabel.config(background="yellow", text=f"Итог: {game.resultView()}")
        for btn in buttons:
            btn.pack_forget()
        questionLabel.pack_forget()
        restartButton.pack(pady=20)
        exitButton.pack(anchor="s")
    else:
        updateTheScreen()
        resultLabel.pack_forget()
        for btn in buttons:
            btn.config(state="normal")
# просто выход че еще сказать
def exitGame():
    window.destroy()
exitButton = tk.Button(window, text="Выход.", font=("Arial", 20), background="black", fg="red", command=exitGame)
exitButton.pack(anchor="s",pady=15)

window.mainloop()