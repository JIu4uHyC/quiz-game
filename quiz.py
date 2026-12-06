# quiz.py — класс Quiz: вся логика викторины, без интерфейса

import random
from questions import QUESTIONS


class Quiz:
    def __init__(self):
        self.questionsList = list(QUESTIONS)
        self.questionsList
        self.questNumber = len(self.questionsList)
        self.currentQuest = 0
        self.playerPoints = 0
        self.isOver = False
    
    def getCurrQuestion(self):
        if self.isOver :
            return None
        return(self.questionsList[self.currentQuest])
    def checkAnswer(self, userImport):
        if self.isOver:   # чек на конец игры
            return False
        rightQuest = self.getCurrQuestion()["answer"]
        if userImport == rightQuest: #свверяем ввод короч и берем ответ ссылаясь на книжку с нашими вопросами
            self.playerPoints += 1
            if self.playerPoints >= len(self.questionsList):
                self.isOver = True
            return True
        else:
            if self.playerPoints >= len(self.questionsList):
                self.isOver = True
            return False
    def goToNextQuest(self): # смена индекса вопроса и проверка их окончание 
        self.currentQuest += 1
        if self.currentQuest >= len(self.questionsList):
            self.isOver = True

    def isFinishedYet(self): # прост если понадобится чекать окочнание вручну.ю
        return self.isOver

    def resultView(self):
        if self.playerPoints >= self.questNumber - 2:
            text = "Отлично, полное мамбо джамбо, мэнчик"
        elif self.playerPoints >= self.questNumber /2:
            text = "Непллохо, но чета-чета есть"
        elif self.playerPoints <= self.questNumber / 2:
            text = "Nah maan ну это не мамбо джамбо"
        return text

    def restart(self):
        self.currentQuest = 0
        self.playerPoints = 0
        self.isOver = False
        self.questionsList = list(QUESTIONS)
        random.shuffle(self.questionsList)
