print("hello and welcome to kingdavid project")
print("and here im going to bring out list of")
print("physics formula that u will have to chose")
print("from in which i will help u to solve")
print("force = mass x acceleration")
print("voltage = current(v) x resistance")
print("wave speed = frequency x wavelength")
print("P.E = mass x acc. due to gravity x height")
print("work(J) = force(N) x distance(m)")

response = input("now from letter a-e chose the one that u wish to solve").lower()

if response == "a":
    print("the formula for a is F=ma")
    m = float(input("enter the value of mass here==> "))
    a = float(input("enter the value of acceleration here==> "))
    F = m*a
    print("the formula for a is")
    print(F)

if response == "b":
    print("the formula for b is V = IR")
    I = int(input("enter the value of i here==> "))
    R = float(input("enter the value of R here==> "))
    V = I*R
    print("the formula for V=IR is")
    print(V)

if response == "c":
    print("the formula for c is v = fn")
    f = float(input("enter the value of f here==> "))
    n = float(input("enter the value of n here==> "))
    v = f*n
    print("the formula for v=fn is")
    print(v)

if response == "d":
    print("the formula for d is P.E = mgh")
    m = float(input("enter the value of mass here==> "))
    g = float(input("enter the value of g here==> "))
    h = float(input("enter the value of h here==> "))
    P = m*g*h
    print("the formula for P.E=mgh is")
    print(P)

if response == "e":
    print("the formula for e is W = Fd")
    F = float(input("enter the value of F here==> "))
    d = float(input("enter the value of d here==> "))
    W = F*d
    print("the formula for W=Fd is")
    print(W)

else:
    print("your answer is invalid ")