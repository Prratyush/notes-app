from notes import addnote,viewnotes,deletenotes
def run():
    while True:
        print("\n1. Read the content.")
        print("2.Add content")
        print("3.Delet note")
        print("4.Exit")

        choice=input("Enter your choice:")

        if choice=="1":
            viewnotes()
        
        elif choice=="2":
            addnote()
        
        elif choice=="3":
            deletenotes()

        elif choice=="4":
            print("App closed")
            break

        else:
            print("invalid")

if __name__=="__main__":
    run()   