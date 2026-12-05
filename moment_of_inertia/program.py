PI = float(3.14159265)

# Origin O at the bottom left corner, x-axis along the base, y-axis along the left side.
# Shape = right triangle (160 x 160) - rectangle (60 x 20) - semicircle (r = 30). 

L = float(input("Enter the side of Triangle: "))
r = float(input("Enter the radius of semicircle:  "))
w = float(input("Enter the width of rectangle along hypotenuse: "))
t = float(input("Enter the height of rectangle perpendicular to hypotenuse: "))
# According to the problem statement, L = 160; r = 30; w = 60; t = 20
At = Qx = Qy = IxO = IyO = 0

s = float(2**(1/2))
d = float((4*r)/(3*PI))
sg = [1, -1, -1]
A  = [0, 0, 0]
x  = [0, 0, 0]
y  = [0, 0, 0]
Ix = [0, 0, 0]
Iy = [0, 0, 0]

# Part 1: Triangle
A[0] = 0.5 * L * L
x[0] = y[0] = L / 3
Ix[0] = Iy[0] = L * L * L * L / 36

# Part 2: Rectangle (Tilted 45 deg)
A[1] = w * t
x[1] = y[1] = (L / 2) - ((t / 2) / s)
Ix[1] = Iy[1] = ((t * w * w * w / 12) + (w * t * t * t / 12)) / 2

# Part 3: Semicircle (centre is t = 20mm below hypotenuse)
A[2] = PI * r * r / 2
x[2] = y[2] = (L / 2) - (t / s) - (d / s)
Ix[2] = Iy[2] = (PI * r * r * r * r / 8) - (A[2] * d * d / 2)

for i in range (3):
    At  =  At + sg[i] * A[i]
    Qx  =  Qx + sg[i] * A[i] * y[i]
    Qy  =  Qy + sg[i] * A[i] * x[i]
    IxO = IxO + sg[i] * (Ix[i] + A[i] * y[i] * y[i])
    IyO = IyO + sg[i] * (Iy[i] + A[i] * x[i] * x[i])

xbar = Qy / At
ybar = Qx / At
Ixc  = IxO - (At * ybar * ybar)
Iyc  = IyO - (At * xbar * xbar)

print("Area                 A   = " + str(round(At, 2)) + "mm^2")
print("Centroid             xc  = " + str(round(xbar, 2)) + "mm, yc = " + str(round(ybar, 2)) + "mm")
print("About Centroidal x   Ixc = " + "{:.4e}".format(Ixc) + "mm^4")
print("About Centroidal y   Iyc = " + "{:.4e}".format(Iyc) + "mm^4")
print("About x-axis         Ix  = " + "{:.4e}".format(IxO) + "mm^4")
print("About y-axis         Iy  = " + "{:.4e}".format(IyO) + "mm^4")