class Tree:
    def __init__(self):
        self.root = None
    def Balance(self,x):
        if x.left==None and x.right==None:
            return 0
        elif x.left==None or x.right==None:
            if x.left:
                return x.left.height
            return 0-x.right.height
        return x.left.height-x.right.height
    def updateHeight(self,x):
        if x.left==None and x.right==None:
            x.height = 0
        elif x.left==None or x.right==None:
            x.height = 1+(x.left.height if x.left else x.right.height)
        else:
            x.height = 1+max(x.left.height,x.right.height)
    def leftRotate(self,z):
        y = z.right
        t = y.left
        par = z.par
        y.left = z
        z.right = t
        y.par = par
        z.par = y
        if t is not None:
            t.par = z
        if par:
            if par.left==z:
                par.left = y
            else:
                par.right = y
        self.updateHeight(y)
        self.updateHeight(z)
        return y
    def rightRotate(self,z):
        y = z.left
        t = y.right
        par = z.par
        y.right = z
        z.left = t
        y.par = par
        z.par = y
        if t is not None:
            t.par = z
        if par:
            if par.left==z:
                par.left = y
            else:
                par.right = y
        self.updateHeight(y)
        self.updateHeight(z)
        return y
    def RLrotate(self,z):
        z.right = self.rightRotate(z.right)
        return self.leftRotate(z)
    def LRrotate(self,z):
        z.left = self.leftRotate(z.left)
        return self.rightRotate(z)
    def insert(self,x):
        if self.root==None:
            self.root=x
            return
        wanted = self.root
        while wanted:
            par = wanted
            if wanted.ID<x.ID:
                wanted = wanted.right
            else:
                wanted = wanted.left
        if par.ID<x.ID:
            par.right = x
        else:
            par.left = x
        x.par = par
        self.rebalance(par)
    def rebalance(self,par):
        if par is None:
            return
        while par:
            self.updateHeight(par)
            bal = self.Balance(par)
            if bal<-1:
                if self.Balance(par.right)<=0:
                    par = self.leftRotate(par)
                else:
                    par = self.RLrotate(par)
            elif bal>1:
                if self.Balance(par.left)>=0:
                    par = self.rightRotate(par)
                else:
                    par = self.LRrotate(par)
            if par.par is None:  
                self.root = par
            par = par.par
    def search(self,SID):
        wanted = self.root
        while wanted:
            if wanted.ID==SID:
                return wanted
            elif wanted.ID<SID:
                wanted = wanted.right
            else:
                wanted = wanted.left
        return None
    def addSub(self,SID,subs):
        node = self.search(SID)
        if node is None:
            return None
        if isinstance(subs,list):
            node.sub += subs
        else:
            node.sub.append(subs)
    def removeSub(self,SID,subs):
        node =self.search(SID)
        if node is None:
            return None
        if isinstance(subs,list):
            for x in subs:
                node.sub.remove(x)
        else:
            node.sub.remove(subs)
    def updateCGPA(self,SID,cgpa):
        node =self.search(SID)
        if node is None:
            return None
        node.CGPA = cgpa
    def update_year_semester(self, sid, year,semester):
        node = self.search(sid)
        if not node:
            return None
        if year is not None:
            node.year = year
        if semester is not None:
            node.sem = semester
    def delete(self,SID):
        node = self.search(SID)
        if node is None:
            return None
        if node.left is not None and node.right is not None:
            temp = node.right
            while temp.left:
                temp = temp.left
            node.ID = temp.ID
            node.name = temp.name
            node.CGPA = temp.CGPA
            node.Program = temp.Program
            node.year = temp.year
            node.sem = temp.sem
            node.sub = temp.sub[:]
            node = temp
        child = node.left if node.left else node.right
        if node == self.root:
            self.root = child
        elif node.par.left==node:
            node.par.left = child
        elif node.par.right==node:
            node.par.right = child
        self.rebalance(node.par)
    def inorder(self,node):
        if node is None:
            return []
        return self.inorder(node.left) + [node] + self.inorder(node.right)
    def displayStudents(self):
        lst = self.inorder(self.root)
        for node in lst:
            print(f"ID={node.ID}, Name={node.name}, CGPA={node.CGPA}, Program={node.Program}, Year={node.year}, Sem={node.sem}, Subjects={node.sub}")
    def CGPAsort(self):
        positions = self.inorder(self.root)
        n = len(positions)
        for i in range((n-1)//2,-1,-1):
            p = i
            while True:
                largest = p
                lchild = 2*p+1
                rchild = 2*p+2
                if lchild<n and positions[lchild].CGPA<positions[largest].CGPA:
                    largest = lchild
                if rchild<n and positions[rchild].CGPA<positions[largest].CGPA:
                    largest = rchild
                if largest!=p:
                    positions[p],positions[largest] = positions[largest],positions[p]
                    p = largest
                else:
                    break
        for i in range(n-1,-1,-1):
            positions[i],positions[0]=positions[0],positions[i]
            p=0
            while True:
                largest = p
                lchild = 2*p+1
                rchild = 2*p+2
                if lchild<i and positions[lchild].CGPA<positions[largest].CGPA:
                    largest = lchild
                if rchild<i and positions[rchild].CGPA<positions[largest].CGPA:
                    largest = rchild
                if largest!=p:
                    positions[p],positions[largest] = positions[largest],positions[p]
                    p = largest
                else:
                    break
        return positions
    def topCGPA(self,k):
        positions = self.CGPAsort()
        if len(positions)<k:
            print("K students are not present")
            return
        for i in range(k):
            node = positions[i]
            print(f"ID={node.ID}, Name={node.name}, CGPA={node.CGPA}, Program={node.Program}, Year={node.year}, Sem={node.sem}, Subjects={node.sub}")
    def DegreeTopCGPA(self,program,k):
        positions = self.CGPAsort()
        n = len(positions)
        top = []
        for i in range(n):
            node = positions[i]
            if node.Program == program:
                top.append(node)
            if len(top)==k:
                break
        for node in top:
            print(f"ID={node.ID}, Name={node.name}, CGPA={node.CGPA}, Program={node.Program}, Year={node.year}, Sem={node.sem}, Subjects={node.sub}")
    def totalStudents(self):
        positions = self.inorder(self.root)
        return len(positions)
    def totalDegree(self,degree):
        positions = self.inorder(self.root)
        count = 0
        for i in positions:
            if i.Program == degree:
                count+=1
        return count
    def totalSub(self,sub):
        positions = self.inorder(self.root)
        count = 0
        for i in positions:
            if sub in i.sub:
                count+=1
        return count