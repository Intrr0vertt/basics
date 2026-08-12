class TextEditor:
    def __init__(self):
        self.text = ""
        self.stack = []

    def add_text(self, new_text):
        self.stack.append(self.text)
        if self.text:
            self.text += " " + new_text
        else:
            self.text = new_text
        print("Text added.")

    def display(self):
        if self.text:
            print("Current Text:", self.text)
        else:
            print("Editor is empty.")

    def undo(self):
        if self.stack:
            self.text = self.stack.pop()
            print("Undo successful.")
        else:
            print("No previous state available.")

editor = TextEditor()

while True:
    print("\n1. Add Text")
    print("2. Display Text")
    print("3. Undo")
    print("4. Exit")

    choice = int(input("Enter your choice: "))

    if choice == 1:
        text = input("Enter text: ")
        editor.add_text(text)

    elif choice == 2:
        editor.display()

    elif choice == 3:
        editor.undo()

    elif choice == 4:
        print("Exiting...")
        break

    else:
        print("Invalid choice.")