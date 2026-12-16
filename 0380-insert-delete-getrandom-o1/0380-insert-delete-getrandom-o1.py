class RandomizedSet:

    def __init__(self):
        self.l=[]
        self.mp={}

    def insert(self, val: int) -> bool:
        if val in self.mp:
            return False
        self.mp[val]=len(self.l)
        self.l.append(val)
        return True

    def remove(self, val: int) -> bool:
        if val not in self.mp:
            return False
        index=self.mp[val]
        last=self.l[-1]
        self.l[index]=last
        self.mp[last]=index
        self.l.pop()
        del self.mp[val]
        return True

    def getRandom(self) -> int:
        return choice(self.l)
        


# Your RandomizedSet object will be instantiated and called as such:
# obj = RandomizedSet()
# param_1 = obj.insert(val)
# param_2 = obj.remove(val)
# param_3 = obj.getRandom()