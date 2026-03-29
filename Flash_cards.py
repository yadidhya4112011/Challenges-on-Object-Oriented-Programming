class flashcard:
    def __init__(self, word, meaning):
        self.word = word
        self.meaning = meaning
    
    def __str__(self):
        #we will return a string
        return self.word + ':' + self.meaning


cards = []
print("Wwelcome to flashcard application")
while(True):
    word = input("enter the name you want to add to flashcard :")
    meaning = input("enter ther meaning of the word :")
    cards.append(flashcard(word,meaning))

    option = int(input(" Type 1 to continue / 0 to quit"))
    if option == 0:
        break

for i in cards:
    print(i)    