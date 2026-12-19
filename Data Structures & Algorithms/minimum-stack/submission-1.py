class MinStack:
    #given stack functions we need to write the logic to
    #questions: how to use self? would a good apporach be to write the funcitons as a normal stack and then adhere to the minstack format?
    #diff between stack and minstack?
    #pop,top,getmin will always be non-empty
    #goal is to get O(1)time
    def __init__(self):
        self.stack = []
        self.minStack = []

    #we can utilize both stacks, minstack to track min, stack to keep minstack insync


    #ex: minStack.push(1) = [1]
    #minStack.push(2)= [1, 2]
    #minStack.push(0)= [1,2,0]
    def push(self, val: int) -> None:
        self.stack.append(val) #normal stack = [1, 2, 0]
        #handle minStack
        #case: new min or empty
        if not self.minStack or val < self.minStack[-1]:  #empty minStack = []
            self.minStack.append(val) #add new min
        #no new min
        else: #minStack = [1, 1, 0].
            self.minStack.append(self.minStack[-1])
        #keep the lengths of both stacks in sync 

    def pop(self) -> None: 
        #dont have to write if empty case bc of constraint, but is good practice
        self.stack.pop() #regular stack pop is done
        self.minStack.pop() #keeping length of both stacks
        #question do we pop our min val from the min stack?

    def top(self) -> int:
        return self.stack[-1] #returning the top of the stack
        return self.minStack[-1]

    def getMin(self) -> int:
        return self.minStack[-1]
        
