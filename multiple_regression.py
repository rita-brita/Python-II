import numpy as np

data=[
[2,1200,10,20],
[3,1500,7,35],
[3,1400,8,30],
[4,2000,9,40]
]

X=[]
Y=[]

for row in data:
        X.append([1]+row[:-1])
        Y.append(row[-1])

#print(X)
#print(Y)

X=np.array(X)
Y=np.array(Y)

XT=X.T
#print("\nTranspose:",XT)

XTX=XT.dot(X)

#print("\npdt of XTX is :",XTX)

XTX_inv = np.linalg.inv(XTX)

#print("\nInverse of XTX:")
#print(XTX_inv)

XTY = XT.dot(Y)

#print("\nXTY:")
#print(XTY)

B = XTX_inv.dot(XTY)

print("\nRegression Coefficients:")
print(B)
