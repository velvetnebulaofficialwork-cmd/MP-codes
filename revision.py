from cmath import sqrt,phase,pi
from math import atan
import matplotlib.pyplot as plt

z1= 3 + 4j  #1st method

x,y= 3,4
z2= complex( x,y )  #2nd method
print(z1,z2, sep="\n")

#accessing real and imag parts
x= z2.real
y= z2.imag
print(x,y)

#conjugate of complex

zconj= z2.conjugate()   #built-in
zconj_= complex( x,-y )
print(zconj,zconj_,sep="\t")

#modulus
z2= 3+4j
mod= abs( z2 )  #buuilt in
print( mod )

def mod( z ):   #function define
    x,y= z.real, z.imag
    return ( sqrt( x**2 + y**2) )

mod_= mod(z2)   #function call
print(mod_)

z1= 3+4j
z2= 4+5j

print( z1+z2, z1-z2,z1*z2,sep= "\n" )

x1,y1,x2,y2= z1.real, z1.imag, z2.real, z2.imag

print(complex( x1+x2, y1+y2 ),complex( x1-x2, y1-y2 ),complex( x1*x2 - y1*y2, x1*y2 + y1*x2 ))

if z2==0:
    print( "division by zero is undefined." )
else: 
    print(z1/z2)

plt.scatter( z1.real, z1.imag  )
plt.scatter( z2.real, z2.imag)
plt.grid()
plt.show()

#argument of complex

arg= phase(z1)  #builtin

def arg(z):
    x,y= z.real,z.imag

    if ( x>0 and y>0 ) or ( x>0 and y<0 ):
        return (    atan(y/x)   )
    elif ( x<0 and y>0 ):
        return ( pi + atan(y/x) )
    elif ( x<0 and y<0 ):
        return ( -pi + atan(y/x) )
    else:
        return "invalid input"


z1= 3+4j
z2= -3+4j
z3= -3-4j

print( phase(z1),arg(z1),phase(z2),arg(z2),phase(z3),phase(z3),sep="\n" )

from cmath import phase,pi, exp,cos,sin
import matplotlib.pyplot as plt 
z= 3+4j
r= abs(z)
arg= phase(z)

def cpolar(z):
    r,arg= abs(z),phase(z)
    print(f"Polar form: modulus={r}, argument={arg}")
 
print(f" z= {r}*exp( {arg}j ) "  )

n= int(input("enter no. of roots: "))

def croot(z,n):
    r,arg= abs(z), phase(z)
    roots, roots_ = [  ],[]
    for k in range(n):
        root= (r**(1/n)) * exp( complex( 0 , ( arg + 2*k*pi)/n ) )
        roots.append(root)
    return roots

root= croot(z, n)
for i in root:
    print(f"in cartesian form: {i}")
    cpolar(i)
    

def cplot(z):       #z will be a list of complex numbers.
    x= [ i.real for i in z ]
    y= [ i.imag for i in z ]

    plt.scatter( x,y, color= "blue" )
    for i in range(len(x)):
        plt.plot([0,x[i]],[0,y[i]], linestyle="--",color='grey')


cplot(root)
plt.xlabel("real part")
plt.ylabel("imaginary part")
plt.grid()
plt.show()

#to translate a list of complex no.
import matplotlib.pyplot as plt
from numpy import linspace
from cmath import pi,cos,sin,phase
z= [(2+1j),(-3+2j),(-1-3j)]
a,b=2,3
# def ctranslation(z,a,b):
#     x= [i.real for i in z ]
#     y= [ i.imag for i in z ]

#     x_= [ i+a for i in x ]  #real prarts of z'
#     y_= [ i+b for i in y ]  #imaginary parts of z'
    
#     z_= [ complex(x_[i],y_[i]) for i in range(len(z))]
    
#     plt.scatter( x,y , color="blue")
#     plt.scatter( x_,y_,color="red",label=f"translated by ({a},{b})" )
#     for i in range(len(z)):
#         plt.plot( [x[i],x[i-1]],[y[i],y[i-1]] , color="grey", linestyle="--")
#         plt.plot( [x_[i],x_[i-1]],[y_[i],y_[i-1]] , color="grey", linestyle="--")
        
#         plt.plot( [x[i],x_[i]],[y[i],y_[i]] , color="orange")

# ctranslation(z,2,3)

def cscale(z,a,b,lbl):
    x,y= z.real,z.imag
    r= abs(z)
    arg= phase(z)
    t= linspace( 0, 2*pi, 200 )
    circlez= [  ]
    for i in t:
        circlez.append( r*complex( cos(i),sin(i) ) )
    x= [i.real*a for i in circlez]
    y= [i.imag*b for i in circlez]
    plt.plot(x,y, label= f"{lbl}")
z= 3+4j
a,b= 2,3
cscale( z,1,1,"z= 3+4j" )
cscale(z,2,3,"z scaled by (2,3)")




plt.grid()
plt.legend()
plt.axis("equal")
plt.xlabel("real part")
plt.ylabel(  " imaginary part")
plt.show()

    