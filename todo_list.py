
class TodoList:

    def __init__(self):
        self.tasks = []
    
    def addTask(self , task: str):
        self.tasks.append(task)
    
    def modifyTask(self, taskno:int , task: str):

        if(taskno < 1 or taskno > len(self.tasks)):
            print("Invalid taskno")
        else:
            self.tasks[taskno-1] = task
    def removeTask(self , taskno : int):
        if(taskno < 1 or taskno > len(self.tasks)):
            print("Invalid taskno")
        else :
         del self.tasks[taskno-1]
    def show(self):

        for i in range(len(self.tasks)):
            print(f"{i+1}. {self.tasks[i]}")


def main():

    todo = TodoList()

    while True:
        print("="*20)
        print("1. Add task")
        print("2. Remove task")
        print("3. Modify task")
        print("4. Show tasks")
        print("5. exit")
        print("="*20)

        try:
             op = int(input("Enter choice : "))
             if op == 1:
                task = input("task :- ")
                todo.addTask(task)
             elif op == 2:
                todo.show()
                taskno = int(input("taskno :- "))
                todo.removeTask(taskno)
             elif op == 3:
               todo.show()
               taskno = int(input("taskno :- "))
               task = input("task :- ")
               todo.modifyTask(taskno,task)
             elif op == 4:
               todo.show()
             elif op == 5:
              break
        except ValueError:
           print("choise must be in number")
       
    pass

if __name__ == "__main__":
   main()