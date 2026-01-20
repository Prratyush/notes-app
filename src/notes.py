def addnote():
    note=input("Enter your note: ")
    with open("/Users/prratyush/Desktop/personal/notesapp/notes.txt","a") as file:
        file.write(note+"\n")
    print("Note saved")

def viewnotes():
    with open("/Users/prratyush/Desktop/personal/notesapp/notes.txt","r") as file:
        print("\n----Your Notes----")
        print(file.read())

def deletenotes():
    with open("/Users/prratyush/Desktop/personal/notesapp/notes.txt","r") as file:
        notes=file.readlines()
    if not notes:
        print("No notes")
        return
    print("\n Your notes:")
    for i,note in enumerate(notes,start=1):
        print(f"{i}.{note.strip()}")
    
    choice = int(input("Enter note number to delete:"))
    if 1<=choice<=len(notes):
        notes.pop(choice-1)

        with open("/Users/prratyush/Desktop/personal/notesapp/notes.txt","w") as file:
            file.writelines(notes)
            print("note deleted")
    else:
        print("invalid choice.")


