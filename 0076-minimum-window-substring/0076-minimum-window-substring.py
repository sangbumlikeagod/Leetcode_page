class Pointer:
    num = 0
    lst = []
    l = -1
    r = -1

    def __init__(self, lst):
        self.lst = lst
        self.num = 0
        self.l = -1
        self.r = -1

    def addnum(self):
        if self.r >= len(self.lst) - 1:
            return False
        self.r += 1
        return True
        
    
    def is_moveable(self):
        return self.r < len(self.lst) - 1

    def shift(self):
        self.l += 1
        self.r += 1

    def get_boundary(self):
        return (
            self.lst[self.l + 1], 
            self.lst[self.r]
        )

    def __repr__(self):
        return f"{self.l} {self.r} {self.lst}"

class PointerCluster:
    dct = {}
    pointers = {}
    minimumLength = 100001
    maxL = -1
    maxR = 100001
    t = ""
    s = ""
    def __init__(self, dct, t, s):
        self.dct = dct
        self.t = t
        self.s = s
        self.pointers = {}
        minimumLength = 100001
        maxL = -1
        maxR = 100001

    def initialize(self):
        for c in self.t:
            pointer = self.pointers.get(
                c,
                Pointer
                (
                    self.dct.get(
                        c, 
                        []
                    ),
                )
            )
            # print(self.pointers)
            if pointer.addnum() == False:
                return False
            self.pointers[c] = pointer


        return True

    def check(self):

        while True:
            l = 100001
            r = -1
            lp = None
            for k, pointer in self.pointers.items():
                tl, tr = pointer.get_boundary()
                if tl < l:
                    l = tl
                    lp = pointer
                if tr > r:
                    r = tr
            if (r - l) < self.minimumLength:
                self.maxL = l
                self.maxR = r
                self.minimumLength = r - l
                # print(
                #     self.maxL, 
                #     self.maxR)
            
            
            if not lp.is_moveable():
                break
            # print(lp, lp.is_moveable())
            lp.shift()
            



    def answer(self):
        return self.s[self.maxL : self.maxR + 1]
    


class Solution:
    def minWindow(self, s: str, t: str) -> str:
        # dct 초기화 
        dct = {}
        for idx, c in enumerate(s):
            lst = dct.get(c, [])
            lst.append(idx)
            dct[c] = lst


        cluster = PointerCluster(
            dct,
            t,
            s
        )
        if not cluster.initialize():
            return ""
        cluster.check()

        return cluster.answer()
        