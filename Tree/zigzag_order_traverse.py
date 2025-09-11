class Queue:
    def __init__(self):
        self.q = []
        self.front = None
        self.rear = None

    def push(self,data):
        self.q.append(data)
        if self.front is None:
            self.front = 0
        self.rear = len(self.q) -1
    
    def pop(self):
        if len(self.q) == 0:
            return -1
        x = self.q[self.front]
        self.front += 1
        if self.front == len(self.q):
            self.q = []
            self.front = None
            self.rear = None
        return x
    def getFront(self):
        if len(self.q) == 0:
            return -1
        return self.q[self.front]
    
    def size(self):
        if len(self.q) == 0:
            return 0
        return len(self.q) - self.front
    
class solution:
    def zigzag_order(self,root):
        queue = Queue()
        ans = []
        if root is None:
            return ans
        queue.push(root)
        ans.append([root.val])
        while queue.size()>0:
            l = queue.size()
            level = []
            for i in range(l):
                front = queue.pop()
                if front.left != None:
                    level.append(front.left.val)
                    queue.push(front.left)

                if front.right != None:
                    level.append(front.right.val)
                    queue.push(front.right)  

            if len(level) != 0:
                if len(ans) % 2 == 1:
                    level.reverse()
                ans.append(level)
        return ans 

class node:
    def __init__(self,val):
        self.val = val
        self.left = None
        self.right = None

root = node(2)
root.left = node(3)
root.right = node(5)
root.left.right = node(8)
print(solution().zigzag_order(root))
        