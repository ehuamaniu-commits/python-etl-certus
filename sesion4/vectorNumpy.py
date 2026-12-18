import numpy as np

v = np.array([14, 16, 18])

a = np.array([[14, 16, 18], [12, 15, 18]])

print(a.shape)
print(a.dtype)



print (a.mean(axis=1))


# Adjustes de datos
ajuste = np.array([1, 0, 2])
b = a + ajuste
print(b)


