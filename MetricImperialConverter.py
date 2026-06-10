def FtToMtr(x):
    m=x*0.30
    return (m)
def MtrToFt(x):
    ft=x*3.28
    return (ft)
def KgToLbs(x):
    lbs=x*2.205
    return (lbs)
def LbsToKg(x):
    kg=x*0.453
    return (kg)
z=''
while True:
    z=input ('(Meter to Feet), (Feet to Meter), (Kg To Lbs), (Lbs to Kg): ')
    if z=='meter to feet':
        try:
            y=float(input('Pick Num to Convert (Meter To Feet): '))
            print(MtrToFt(y))
            break
        except ValueError:
            print ('Sorry Undefined!')
    elif z=='feet to meter':
        try:
            y=float(input ('Pick Num to Convert (Feet To Meter): '))
            print(FtToMtr(y))
            break
        except ValueError:
            print ('Sorry Undefined')
    elif z=='kg to lbs':
        try:
            y=float(input ('Pick Num to Convert (Kg To Pound): '))
            print(KgToLbs(y))
            break
        except ValueError:
            print ('Sorry Undefined')
    elif z=='lbs to kg':
        try:
            y=float(input ('Pick Num to Convert (Pound to Kg): '))
            print(LbsToKg(y))
            break
        except ValueError:
            print ('Sorry Undefined')
    else:
        print ('Sorry Try Again!')