import math as m

def print_intro():
    line_end = "____________________________________________________________________________________________________"
    
    '''
    Don't Try to find inital velocity and acceleration because it will throw error i will fix it as soon as possible
    '''
    
    print("RECRILINEAR MOTION WITH CONSTANT ACCELERATION")
    print(line_end + "\n")
    
    print("This program is made by PARTH SHIRUDE")
    print("Batch : 2024 - 25, Class : D _ 63")

    print(line_end + "\n")
    
    print(" NOTE ")
    print("_________")
    print("\nINITIAL AND FINAL VELOCITIES ARE IN [m/s]")
    print("ACCELERATION IS IN [m/s^2]")
    print("DISPLACEMENT IS IN [m]")
    print("TIME IS IN [s]\n")
    
    print(line_end + "\n")

print_intro()


def inputs ():

    line_end = "____________________________________________________________________________________________________"

    a=str(input('Do you want to enter acceleration? ')).lower()
    if a=='y' or a=='yes':
        acceleration=float(input('enter the acceleration:'))
    else:
        a=0
        acceleration=0
        pass

    t=str(input('\nDo you want to enter time? ')).lower()
    if t=='y' or t=='yes':
        time=float(input('enter the time:'))
    else:
        t=0
        time=0
        pass

    u=str(input('\nDo you want to enter initial velocity?')).lower()
    if u=='y' or u=='yes':
        initial_vel=float(input('enter the initial velocity:'))
    else:
        u=0
        initial_vel=0
        pass

    v=str(input('\nDo you want to enter Final velocity?')).lower()
    if v=='y' or v=='yes':
        Final_vel=float(input('enter the Final velocity:'))
    else:
        v=0
        Final_vel=0
        pass

    s=str(input('\nDo you want to enter Displacement?')).lower()
    if s=='y' or s=='yes':
        Displacement=float(input('enter the Displacement:'))
    else:
        s=0
        Displacement=0
        pass

    print(line_end)

    return acceleration,time,initial_vel,Final_vel,Displacement

acceleration,time,initial_vel,Final_vel,Displacement=inputs()

def FV(acceleration,time,initial_vel,Final_vel,Displacement):

    line_end = "____________________________________________________________________________________________________"

    if acceleration!=0 and time!=0 and initial_vel!=0 and Displacement==0 and Final_vel==0 :
        Final_vel=initial_vel + (acceleration*time)
        print('\nFinal velocity of particle is:',Final_vel)

        Displacement=((Final_vel**2)-(initial_vel**2))/(2*acceleration)
        print('\nDisplacement of particle is:',Displacement)

        print(line_end)

    else:
        pass

    if acceleration!=0 and initial_vel!=0 and Displacement!=0 and time==0 and Final_vel==0:
        Final_vel=(initial_vel**2)+(2*acceleration*Displacement)
        print('\nFinal velocity of partical is:',m.sqrt(abs(Final_vel)))

        time=(Final_vel-initial_vel)/acceleration
        print('\nTime required for journey:',time)

        print(line_end)

    else:
        pass

    if initial_vel!=0 and time!=0 and Displacement!=0 and acceleration==0 and Final_vel==0:
        acceleration=(2*(Displacement-(initial_vel*time)))/(time**2)
        print('\nAcceleration of particle is:',acceleration)

        Final_vel=initial_vel+(acceleration*time)
        print('\nFinal velocity of particle is:',Final_vel)

        print(line_end)

    else:
        pass

    if time!=0 and Displacement!=0 and acceleration!=0 and initial_vel==0 and Final_vel==0:
        initial_vel=(Displacement-(0.5*acceleration*(time**2)))/time
        print('\nInitial velocity of particle is:',initial_vel)

        Final_vel=initial_vel+(acceleration*time)
        print('\nFinal velocity of particle is:',Final_vel)

        print(line_end)

    else:
        pass

    if acceleration!=0 and time!=0 and initial_vel!=0 and Displacement!=0 and Final_vel==0 :
        Final_vel=initial_vel + (acceleration*time)
        print('\nFinal velocity of particle is:',Final_vel)

        print(line_end)

    else:
        pass

FV(acceleration,time,initial_vel,Final_vel,Displacement)

def IV(acceleration,time,initial_vel,Final_vel,Displacement):

    line_end = "____________________________________________________________________________________________________"

    if acceleration!=0 and time!=0 and Displacement!=0 and Final_vel!=0 and initial_vel==0:
        initial_vel=Final_vel-(acceleration*time)
        print('\ninitial velocity of particle is:',initial_vel)

        print(line_end)

    else:
        pass

    if acceleration!=0 and Displacement!=0 and Final_vel!=0 and time==0 and initial_vel==0:
        initial_vel=(Final_vel**2)-(2*acceleration*Displacement)
        print('\nInitial velocity of particle is:',m.sqrt(abs(initial_vel)))

        time=(Final_vel-initial_vel)/acceleration
        print('\nTime required for journey is:',time)

        print(line_end)

    else:
        pass

    if Final_vel!=0 and time!=0 and Displacement==0 and initial_vel==0 and acceleration!=0:
        initial_vel=Final_vel-(acceleration*time)
        print('\nInitial velocity of particle is:',initial_vel)

        Displacement=((Final_vel**2)-(initial_vel**2))/(2*acceleration)
        print('\nDisplacement of particle is:',Displacement)

        print(line_end)

    else:
        pass

IV(acceleration,time,initial_vel,Final_vel,Displacement)

def S(acceleration,time,initial_vel,Final_vel,Displacement):

    line_end = "____________________________________________________________________________________________________"

    if Final_vel!=0 and initial_vel!=0 and acceleration!=0 and time!=0 and Displacement==0:
        Displacement=((Final_vel**2)-(initial_vel**2))/(2*acceleration)
        print('\nDisplacement of particle is:',Displacement)

        print(line_end)

    else:
        pass

    if Final_vel!=0 and initial_vel!=0 and time!=0 and acceleration==0 and Displacement==0:
        acceleration=(Final_vel-initial_vel)/time
        print('\nAcceleration of particle is:',acceleration)

        Displacement=((Final_vel**2)-(initial_vel**2))/(2*acceleration)
        print('\nDisplacement of particle is:',Displacement)

        print(line_end)

    else:
        pass

    if Final_vel!=0 and initial_vel!=0 and acceleration!=0 and time==0 and Displacement==0:
        time=(Final_vel-initial_vel)/acceleration
        print('\nTime required for journey is:',time)

        Displacement=((Final_vel**2)-(initial_vel**2))/(2*acceleration)
        print('\nDisplacement of particle is:',Displacement)

        print(line_end)

    else:
        pass

S(acceleration,time,initial_vel,Final_vel,Displacement)

def A(acceleration,time,initial_vel,Final_vel,Displacement):

    line_end = "____________________________________________________________________________________________________"

    if Final_vel!=0 and initial_vel!=0 and time!=0 and Displacement!=0 and acceleration==0:
        acceleration=(Final_vel-initial_vel)/time
        print('\nAcceleration of particle is:',acceleration)

        print(line_end)

    else:
        pass

    if Final_vel!=0 and initial_vel!=0 and Displacement!=0 and time==0 and acceleration==0:
        acceleration=((Final_vel**2)-(initial_vel**2))/(2*Displacement)
        print('\nAcceleration of particle is:',acceleration)

        time=(Final_vel-initial_vel)/acceleration
        print('\nTime required for journey is:',time)

        print(line_end)

    else:
        pass

A(acceleration,time,initial_vel,Final_vel,Displacement)