#Hi Prof. C! This is my Compound Interest Code! I hope I do this well!
#Also, just a note between the two of us, I do find the whole "leaving comments"
#thing a bit weird and somewhat awkward, but maybe overtime I'll get over it.


#Named Constants (i believe "compounding" and "principal investment" are 
#the only one that isn't a float, hope i'm right!

# iPV = Principal Investment
# fR = Interest Rate
# ft = Number of Periods
# im = Compounding
# fFV = Future Value

#1. INPUT no comments here, just asking questions

print("Welcome to Kev's Compound Interest Calculator!")
sInputPV = input("Enter the starting principal: ")
sInputR = input("Enter the annual interest rate: ")
sInputT = input("For how many years will the account earn interest? ")
sInputM = input("How many times per year is the interest compounded? ")

#2. Convert (i'm adding a lot of parenthesis just cause
#i'm very particular with equations.)

iPV = int(sInputPV)
fR = float(sInputR)
ft = float(sInputT)
im = int(sInputM)

fFinalR = fR * .01

#3. Calculate (i'm adding a lot of parenthesis just cause
#i'm very particular with equations.)

fFV = iPV * ((1+(fFinalR/im)) ** (im * ft))

#I spoke too soon. This part was hands down the hardest part. For some reason, I kept getting $1.
#Kept getting $93,860.35.
#Not even bullshitting, I got this as a result: "$1,051,216,420,023,174,115,857,890,792,615,380,546,334,121,850,336,636,841,779,884,938,198,253,568.00"

sFV = str(fFV)

#4. OUTPUT this part i struggled with a lot, however I did not save the "incorrect" codes. Off the top of
#my head, I struggled with the format at the end. i thought i had to convert it to a string, but i kept
#getting errors. After tweaking, i got this.

print("At the end of " + sInputT + " years, you  will have: $" + format(fFV, "0,.2f"))

#If only you saw the absolute joy on my face when I finally got 1,051.22 after hours of messing around with
#language and referring back and forth with your videos. LETS GO!
