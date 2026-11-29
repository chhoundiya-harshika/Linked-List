class Node:
    def __init__(self, data):
        self.data = data
        self.next = None

class LinkedList:
    def __init__(self):
        self.head = None #list is empty

    def insert_begin(self, data):
        new_node = Node(data)#creation of new node
        new_node.next = self.head
        self.head = new_node

    def append(self, data):
        new_node = Node(data)

        if self.head is None:#if liste is empty assign self.head = newnode
            self.head = new_node
            return

        temp = self.head #take a temp variable for traversing 
        while temp.next is not None: #traver untill last node temp.next is not none condition true 
            # hhencse tep=temp.next temp.next =newnode
            temp = temp.next

        temp.next = new_node

    def insert_position(self, data, pos):
        new_node = Node(data)

        if pos == 1:
            new_node.next = self.head
            self.head = new_node
            return

        temp = self.head

        for i in range(pos - 2):
            if temp is None:
                print("Invalid position")
                return
            temp = temp.next

        if temp is None:
            print("Invalid position")
            return

        new_node.next = temp.next
        temp.next = new_node

    def delete(self, key):
        if self.head is None:
            print("List is empty")
            return

        if self.head.data == key:
            self.head = self.head.next
            return

        temp = self.head

        while temp.next is not None and temp.next.data != key:
            temp = temp.next

        if temp.next is None:
            print("Not found")
        else:
            temp.next = temp.next.next

    def search(self, key):
        temp = self.head
        pos = 1

        while temp is not None:
            if temp.data == key:
                print("Found at", pos)
                return

            temp = temp.next
            pos += 1

        print("Not found")

    def display(self):
        temp = self.head

        while temp is not None:
            print(temp.data, end=" -> ")
            temp = temp.next

        print("None")

    def reverse(self):
        prev = None
        current = self.head

        while current is not None:
            next_node = current.next
            current.next = prev
            prev = current
            current = next_node

        self.head = prev

# Main program
ll = LinkedList()

ll.append(10)
ll.append(20)
ll.append(30)

ll.display()

ll.insert_begin(5)
ll.display()

ll.insert_position(15, 3)
ll.display()

ll.search(20)

ll.delete(15)
ll.display()

ll.reverse()
ll.display()