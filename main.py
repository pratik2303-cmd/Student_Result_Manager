while True:
    try:
        print("1.Add student details")
        print("2.See student details")
        print("3.Exit")
        
        choice = input("Entre here: ")
        
        if choice == "1":
            name = input("Enter student name:")

            mark = int(input("Enter mark:"))
            
            if mark < 0 or mark > 100:
                print("Enter mark between 0 and 100")
                continue

            if mark >= 90:
                grade = "A"
            elif mark >= 80:
                grade = "B"
            elif mark >= 70:
                grade = "C"
            elif mark >= 60:
                grade = "D"
            elif mark >= 30:
                grade = "E"
            else:
                grade = "F"    

            print(f"Grade {grade}")

            with open("result.txt","a") as f:
                f.write(f"Name:{name} | Mark:{mark} | Grade:{grade}\n")

        elif choice == "2":
            with open("result.txt","r") as f:
                t=f.read()
            print(t)

        elif choice == "3":
            print("Program end!")
            break
        else:
            print("Enter 1,2 or 3")

    except ValueError:
        print("Enter numbers only for marks") 