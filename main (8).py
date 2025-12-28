def solve(self,n,a,b,c,cnt):
    if n==1:
        cnt[0]+1
        return cnt
    self.solve(n-1,a,c,b,cnt)
    self.solve(1,a,b,c,cnt)
    self.solve(n-b,a,c,cnt)
    
def towerofhonoi(self, n, fromm, to, aux,):
    cnt=[0]
    self.solve(n,fromm,to,aux,cnt)
    return cnt[0]