from itertools import combinations
def depth(i):return min(i//26,i%26,25-i//26,25-i%26)
def images(i):
 x,y=divmod(i,26)
 return tuple(26*a+b for x1,y1 in [(x,y),(y,x)] for a in (x1,25-x1) for b in (y1,25-y1))
def canon(i,j):
 return min((min(a,b),max(a,b)) for a,b in zip(images(i),images(j)))
edge=[i for i in range(676) if depth(i)<2]
cases=sorted(set(canon(i,j) for i,j in combinations(edge,2)))
if __name__=='__main__':
 from collections import Counter
 print(len(cases),Counter(tuple(sorted([depth(i),depth(j)]))for i,j in cases))

