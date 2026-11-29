class Node:
    def __init__(self,value):
        self.data=value
        self.next=None
    
class LL:
    def __init__(self):
        self.head=None
    
    def insert(self,data):
        newnode=Node(data)
        newnode.next=self.head
        self.head=newnode
    
    def append(self,data):
        newnode=Node(data)
        if self.head is None:
            self.head=newnode
            return
        temp = self.head
        while temp.next is not None:
            temp=temp.next
        temp.next=newnode
        
    def insert_pos(self, data, pos):
        newnode=Node(data)
       
        if pos == 1:
            newnode=self.head
            self.head = newnode
            return
        temp=self.head
        for i in range(pos-2):
            if temp is None:
                print("invalid ps")
                return
            temp=temp.next
            
        if temp is None:
            print("invalid pos")
            return
        
        newnode.next=temp.next
        temp.next=newnode
        
    def delete(self,key):
        if self.head is None:
            print("list is empty")
            return
        
        if self.head.next == key:
            self.head= self.head.data
            return
        temp=self.head
        
        while temp.next is not None and temp.next.data!=key:
            temp=temp.next
            
        if temp.next is None:
            print("not found")
        else:
            temp.next=temp.next.next   
    def display(self):
        temp=self.head
        while temp is not None:
            print(temp.data, end="->")
            temp=temp.next
        print("None")
        
ll=LL()
ll.append(10)
ll.append(120)
ll.append(150)
ll.append(210)
ll.display()
ll.insert(22)
ll.insert_pos(29,3)
ll.display()
ll.delete(120)
ll.display()


print("data is there")
            
        
        
        
    