from dice import play
from exit import exit

print("""==================== WELCOME TO THE DICE GAME ====================\n""")
print("""\n===== PRESS THE NUMBER TO CONTINUE ======\n""")
print("CONTINUE --> [1]")
print("EXIT --> [2]")

while True:
    a = int(input("enter your choice wanna play or not\n>>>"))
    if a == 1:
        print(play())
        print("""---WANT TO PLAY AGAIN ?---\n""")
    elif a == 2:
        exit()
    else:
       print("INVALID INPUT")
       print("CONTINUE --> [1]")
       print("EXIT --> [2]\n")
       continue