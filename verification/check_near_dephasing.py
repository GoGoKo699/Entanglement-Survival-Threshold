"""The test enumerates accepted physical Pauli strings, compares the resulting Bell probability with the exact filter test and checks the one-to-two qubit transition."""
from itertools import product
from fractions import Fraction as F

d = F(1,1000)
eps = 3*d*d
p = [F(1,2)+d, F(1,2)-d-eps, eps/2, eps/2]
a,b = p[0]+p[2], p[1]+p[3]
c,e = a-eps,b-eps
for k in range(1,6):
    probs = [F(0)]*4
    for word in product(range(4), repeat=k):
        if len({i%2 for i in word}) != 1:
            continue
        weight = F(1)
        for i in word:
            weight *= p[i]
        probs[2*(word[0]%2)+sum(i//2 for i in word)%2] += weight
    assert sum(probs) == a**k+b**k
    score = sum(x*x for x in probs)/sum(probs)**2
    print(k, float(score))
    assert (score>F(1,2)) == (c**(2*k)+e**(2*k)>2*(a*b)**k) == (k>1)
print("OK")
