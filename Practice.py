

currentBalance = 0.00

def main():
    global currentBalance

    
    while True:
        userChoice = input("What do you want to do? \n1.Deposit Money \n2.Withdraw \n3.Check balance \n4.Exit \n")
        match userChoice:
            case "1":
                depositAmt = float(input("Enter amount to deposit:\n"))
                depositMoney(depositAmt)

            case "2":
                withrawAmt = float(input("Enter amount to withdraw:\n"))
                if withrawAmt > currentBalance:
                    print("Insufficient Balance")
                    break
                else:
                    withdrawMoney(withrawAmt)

            case "3":
               getBalance()

            case "4":
                exitOption =input("Are you sure you want to exit \nYes or No")
                if exitOption.lower() == "yes":
                    exit()
                else:
                    pass

            case _:
                print("Please enter a valid option")
        
                


def depositMoney(Amt):  
    global currentBalance
    print(f"You have succesfully deposited {Amt}")
    currentBalance += Amt
    #return currentBalance  

def withdrawMoney(Amt):  
    global currentBalance
    currentBalance -= Amt
    print(f"You have succesfully withdrawn {Amt}")
    #return currentBalance

def getBalance():  
    global currentBalance
    print(f"You have {currentBalance}Ghs in your account")

def delBalance():
    pass

def addBalance():
    pass


main()