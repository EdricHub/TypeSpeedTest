from tkinter import *
from phrases import paragraphs
from random import choice

phrase = choice(paragraphs)
start = False
complete = False
line_length = 40
phrase_index = 0

def on_key_press(event):
    global phrase_index
    global start
    global complete

    if complete:
        return
    elif event.keysym == "Shift_L" or event.keysym == "Shift_R":
        pass
    elif event.char == phrase[phrase_index]:
        if not start:
            stopwatch(0)
            start = True
        characters[phrase_index].config(bg="green")
        phrase_index += 1
    elif event.keysym == "BackSpace" and phrase_index > 0:
        phrase_index -= 1
        characters[phrase_index].config(bg="white")
    elif event.char != "":
        if not start:
            stopwatch(0)
            start = True
        characters[phrase_index].config(bg="red")
        phrase_index += 1
    else:
        pass

    if phrase_index >= len(phrase):
        complete = True


def split_words(text):
    words = []
    word = []
    for character in text:
        if character.cget("text") != " ":
            word.append(character)
        else:
            word.append(character)
            words.append(word)
            word = []

        # For the last work
        if text[-1] == character:
            words.append(word)

    return words



def calculate(count):
    correct_chars = 0
    for character in characters:
        if character.cget("bg") == "green":
            correct_chars += 1
    cpm = f"CPM: {round(correct_chars * (60 / count))}"

    words = split_words(characters)
    correct_words = len(words)
    for word in words:
        for char in word:
            if char.cget("bg") == "red":
                correct_words -= 1
                break
    wpm = f"WPM: {round(correct_words * (60 / count))}"

    for i in range(len(wpm)):
        character = Label(window, text=wpm[i], font=("Courier", 16))
        character.grid(row=2, column=i + 10)
    for i in range(len(cpm)):
        character = Label(window, text=cpm[i], font=("Courier", 16))
        character.grid(row=2, column=i + 25)
    print(wpm)
    print(cpm)


def stopwatch(count):
    if complete:
        calculate(count)
        return

    count_display = str(count)
    for i in range(len(count_display)):
        character = Label(window, text=count_display[i], font=("Courier", 16))
        character.grid(row=1, column=i + 20, pady=10)
    window.after(1000, stopwatch, count + 1)


window = Tk()
window.title("Type Speed Tester")
window.geometry("800x400")


instruction = "Start typing to begin"
for i in range(len(instruction)):
    character = Label(window, text=instruction[i], font=("Courier", 16))
    character.grid(row=0, column=i + 10, pady=20)


characters = []
y = 3
for i in range(len(phrase)):
    add_padding = False

    x = i % line_length + 1
    if i % line_length == 0:
        y += 1
    if x == 1:
        add_padding = True

    character = Label(window, text=phrase[i], fg="black", bg="white", font=("Courier", 16))
    characters.append(character)

    if add_padding:
        character.grid(row=y, column=x + 1, padx=(75, 0))
    else:
        character.grid(row=y, column=x + 1)
    print(f"{y}, {x}")


window.bind("<Key>", on_key_press)

window.mainloop()
