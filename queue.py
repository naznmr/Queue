class Queue:
    rear = -1
    front = -1
    def __init__(self, list = None):
        self.list = []
    def enqueue(self, newnumber):
        if newnumber == "none":
            newnumber = "None"
        elif newnumber == "NONE":
            newnumber = "None"
        elif newnumber == "None":
            newnumber = "None"
        else:
            newnumber = int(newnumber)
        self.list.append(newnumber)
        self.rear += 1
        if len(self.list) == 0:
            self.front = -1
            self.rear = -1
        elif len(self.list) == 1:
            self.front = 0
            self.rear = 0
        print(self.list)
        print("front = " + str(self.front))
        print("rear = " + str(self.rear))
    def dequeue(self):
        if self.list[0] == "None":
            self.list.pop(0)
            print(str(self.list[0]) + " is poped.")
        elif self.list[0] == "none":
            self.list.pop(0)
            print(str(self.list[0]) + " is poped.")
        elif self.list[0] == "NONE":
            self.list.pop(0)
            print(str(self.list[0]) + " is poped.")
        else:
            print(str(self.list[0]) + " is poped.")
        self.list.pop(0)
        self.front += 1
        if len(self.list) == 0:
            self.front = -1
            self.rear = -1
        print(self.list)
        print("front = " + str(self.front))
        print("rear = " + str(self.rear))
    def printitems(self):
        print(self.list)
        print("front = " + str(self.front))
        print("rear = " + str(self.rear))
ob = Queue()
try:
    print("1) enqueue")
    print("2) dequeue")
    print("3) print items")
    print("4) exit")
    newnumber = input("Enter a number: ")
    do = int(input("Enter your choice from this list ( 1) enqueue, 2) dequeue, 3) print items, 4)exit ): "))
    if do == 1:
        ob.enqueue(newnumber)
    elif do == 2:
        ob.dequeue()
    elif do == 3:
        ob.printitems()
    elif do == 4:
        exit()
    else:
        print("choose one of the numbers.")
    while do != 4:
        newnumber = input("Enter a number: ")
        do = int(input("Enter your choice from this list ( 1) enqueue, 2) dequeue, 3) print items, 4)exit ): "))
        if do == 1:
            ob.enqueue(newnumber)
        elif do == 2:
            ob.dequeue()
        elif do == 3:
            ob.printitems()
        elif do == 4:
            exit()
        else:
            print("choose one of the numbers in the list.")
except IndexError:
    print("list is empty.")