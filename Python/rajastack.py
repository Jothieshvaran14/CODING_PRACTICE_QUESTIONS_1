def  mainMenu():
	print("*******************")
	print (" Stack Main Menu")
	print ("1. Push Method")
	print ("2. Pop mentods")
	print ("3. Top Method")
	print ("4. Exit")

def displayStack():
	print(myList)
if __name__ == '__main__':
	myList=[]
	while(True):
		mainMenu()
		ch=eval(input("Enter your choice"))
		if (ch == 1):
			val = eval(input ("Enter the value for push in stack"))
			myList.append(val)
			displayStack()
		elif (ch == 2):
			myList.pop()
			displayStack()
		elif (ch == 3):
			print("top is on ", myList[-1])
		elif (ch ==4):
			break
		else :
			print ("Invalid input")
