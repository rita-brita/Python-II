import numpy as np

x=[1,2,3,4]
y=[1,2,1,3]
b=np.polyfit(x,y,2)
print("b=",b)
