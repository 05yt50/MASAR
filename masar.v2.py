print("welcome to masar")
username = str(input("please enter the username: "))
password = str(input("please enter the password: "))
if username == "yahya" and password == "yahya":
    print(f"welcome {username} to masar")
    pls = str(input("are you ready (yes/no): "))
    if pls == "yes":
        name=str(input("enter your name : "))
        print("devlopper yahya: lets start")
        print("="*100)
        print("","    masar masar        masar      masar     masar                      masar",sep="?")
        print("","    masar           masar        masar   masar        masar          masar",sep="?")
        print("="*100)
        print("pls complete the following questions")
        n1=float(input("note sports: "))
        n2=float(input("note math: "))
        n3=float(input("note science: "))
        n4=float(input("note english: "))
        n5=float(input("note history: "))
        n6=float(input("note islamic: "))
        n7=float(input("note arabe: "))
        n9=float(input("note french: "))
        print("="*100)
        print("wait a moment")
        total=(n1+n2+n3+n4+n5+n6+n7+n9) /8 
        if total >= 20:
            print(f"whaat {name} you are laire {total}")
        elif total >= 17:
            print(f"congratulation {name} you passed with a good note of {total}")
        elif total >= 14:
            print(f"congratulation {name} you passed with a note of {total}")
        elif total >= 10:
            print(f"{name} you passed with a note of {total}")
        elif total < 10 :
            print(f"noooo {name} lose total: {total}")
    else:
        print("devlopper yahya: ok see you next time")
else :
    print("error : username or password faild")
    print("user : yahya    password : yahya")
