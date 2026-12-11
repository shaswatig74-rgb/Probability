def a_and_b(a, b):
    if a == 1:
        prob_student = 0.3
        if b == 1:
            prob_dining = 0.75
        else:
            prob_dining = 0.25
        print('Probability of a given b:', prob_dining)

    if a == 2:
        prob_student = 0.7
        if b == 1:
            prob_dining = 0.6
        else:
            prob_dining = 0.4
        print('Probabilityof a given b:', prob_dining)

    prob_a_and_b = prob_student * prob_dining
    return round(prob_a_and_b, 3)

print('Check the probability of any event occuring. First enter your choices.')

print('Is the student a Freshman? \n 1. Yes \n 2. No')
a = int(input('Enter your choice (1/2):'))

print('Is student eating in dining hall? \n 1. Yes \n 2. No')
b = int(input('Enter your choice (1/2):'))

print('Here is the probability of both events occuring :', a_and_b(a,b))


def prob_a1_and_b1(a1,b1, total):
    prob_a1 = orange/total

    prob_b1ga1 = blue/(total-1)

    prob_A1_and_B1 = prob_a1 * prob_b1ga1

    return round(prob_A1_and_B1, 3)

orange = int(input('Enter number of orange balls'))
blue = int(input('Enter number of blue balls'))
total = orange + blue

print('Probability of Getting 1st orange and 2nd blue ball:')
print(prob_a1_and_b1(orange, blue, total))

RS = int(input('Enter number of red shirts: '))
BS = int(input('Enter number of blue shirts:'))        
WS = int(input('Enter number ofwhite shirts:'))

total1 = RS + BS + WS

prob_a2 = BS/total1
prob_b2 = RS/total1

prob_b2ga2 = prob_b2
prob_a2_and_b2 = prob_a2 * prob_b2

print('Probablity that the second shirt is red given that the first shirt is blue: ')
print(round(prob_b2ga2), 3)

print('Probablity that the second shirt is red and the first shirt is blue: ')
print(round(prob_a2_and_b2), 3)
