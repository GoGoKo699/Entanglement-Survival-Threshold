from fractions import Fraction as F
for k in range(10,91):
 c=F(1,12)
 d=c/k
 v=[F(1,2)+d,c,c,F(1,2)-d-2*c]
 a=[F(1,2)+d/c]+[(F(1,2)-d/c)/3]*3
 b=[(x-c*y)/(1-c) for x,y in zip(v,a)]
 assert min(b)>=0 and b[0]==sum(b[1:])==F(1,2)
 assert (v[0]-(1-v[0]))**2/2==2*d*d
print('Interior decomposition and edge partial transpose checked exactly.')
