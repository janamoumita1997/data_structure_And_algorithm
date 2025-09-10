class node:
    def __init__(self,data):
        self.data = data
        self.left = None
        self.right = None

root = node(2)
root.left = node(3)
root.right = node(5)
root.left.right = node(8)

# print(root.left.right.data)


## tree traversal problem no  - 144
#preorder

class pre_traverse:
    def __init__(self):
        self.ans = []
    def preorder(self,root):
        #base condition
        if root == None:
            return
        self.ans.append(root.data)
        self.preorder(root.left)
        self.preorder(root.right)
    def preorder_traversal(self, root):
        self.ans = []
        self.preorder(root)
        return self.ans
# print(pre_traverse().preorder_traversal(root))

#post-order

class post_traverse:
    def __init__(self):
        self.ans = []
    def postorder(self,root):
        #base condition
        if root == None:
            return
        self.postorder(root.left)
        self.postorder(root.right)
        self.ans.append(root.data)
    def postorder_traversal(self, root):
        self.ans = []
        self.postorder(root)
        return self.ans
# print(post_traverse().postorder_traversal(root))

#in-order

class in_traverse:
    def __init__(self):
        self.ans = []
    def inorder(self,root):
        #base condition
        if root == None:
            return
        self.inorder(root.left)
        self.ans.append(root.data)
        self.inorder(root.right)
        
    def inorder_traversal(self, root):
        self.ans = []
        self.inorder(root)
        return self.ans
# print(in_traverse().inorder_traversal(root))

# level order using queue

## prepare a queue class using array

class Queue:
    def __init__(self):
        self.q = []
        self.front = None
        self.rear = None
        self.length = 0

    def push(self,data):
        self.length += 1
        self.q.append(data)
        if self.front == None:  
            self.front = 0
        self.rear = len(self.q) - 1 

    def pop(self):
        if self.length == 0:
            return -1
        self.length -= 1
        x = self.q[self.front]
        self.front += 1
        if self.front == len(self.q):
            self.front = None
            self.rear = None
            self.q = []  
        return x
    def getfront(self):
        if self.front == None:
            return -1
        return self.q[self.front]
    def size(self):
        if self.front is None:
            return 0
        return self.length
# class Queue:
#     def __init__(self):
#         self.q = []
#         self.front = None
#         self.rear = None
#         self.length = 0

#     def push(self,x):
#         self.length += 1
#         self.q.append(x)
#         if self.front == None:
#             self.front = 0
#         self.rear = self.length - 1

#     def pop(self):
#         if len(self.q) == 0:
#             return -1
#         x = self.q[self.front]
#         self.front += 1
#         if self.front == len(self.q):
#             self.front = None
#             self.rear = None
#             self.q = []
#         return x
#     def getfront(self):
#         if len(self.q) == 0:
#             return -1
#         return self.q[self.front]
#     def size(self):
#         if len(self.q) == 0:
#             return 0
#         return len(self.q) - self.front
# queue = queue()
# queue.push(1)
# queue.push(2)
# queue.push(3)
# queue.push(4)
# print(queue.size())
# print(queue.getfront())
# print(queue.pop())
# print(queue.getfront())

class level_traverse:
    def level_order(self,root):
        queue = Queue()
        ans = []
        if root is None:
            return ans
        queue.push(root)
        ans.append([root.data])
        while queue.size() > 0:
            l = queue.size()
            level = []
            for i in range(l):
                print(i)
                front = queue.pop()
                if front.left != None:
                    level.append(front.left.data)
                    queue.push(front.left)
                if front.right != None:
                    level.append(front.right.data)
                    queue.push(front.right)
            if len(level) != 0:
                ans.append(level)
            
        return ans
                
print(level_traverse().level_order(root))
