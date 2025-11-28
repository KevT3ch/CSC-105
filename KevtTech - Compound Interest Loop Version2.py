# Hi Prof. C! This is my Compound Interest Loops code.
# I am definitely nervous for this one, but I am going to
# try my best as always. - KS


#NAMED CONSTANTS




##1. Prompt the user for these required input values: Deposit, Interest Rate Percentage and
##Number of Months, and Goal. Make sure to select the appropriate data type for each.

# iDeposit = int(input("What is the Original Deposit (positive value): "))
# fInterest = float(input("What is the Interest Rate (positive value): "))
# iMonths = int(input("What is the Number of Months (positive value): "))
# iGoal = int(input("What is the Goal Amount (can enter 0 but not negative): ")) 

##2. Perform data validation on the Deposit, Interest Rate Percentage and Number of
##Months, and Goal are numeric using Python error handling which can be found in
##Blackboard. Use Python’s loops to accomplish the three sub-tasks below:

fDeposit = 0
fInterest = 0
iMonths = 0
fGoal = -1

#if iDeposit < 0:
#    print("Input must be a positive numeric value")
# I am not sure if theres a better way of adding that
# to every while loop.
    


    

while fDeposit <= 0:
    try:
        fDeposit = float(input("What is the Original Deposit (positive value): "))
        if fDeposit < 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

while fInterest <= 0:
    try:
        fInterest = float(input("What is the Interest Rate (positive value): "))
        if fInterest < 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

while iMonths <= 0:
    try:
        iMonths = int(input("What is the Number of Months (positive value): "))
        if iMonths < 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

while fGoal < 0:
    try:
        fGoal = float(input("What is the Goal Amount (can enter 0 but not negative): "))
        if fGoal < 0:
            print("Input must be a positive numeric value")
    except ValueError:
        print("Input must be a positive numeric value")

#print("code test done") #I am using this to test the code step by step

## If the contents are not numeric issue a message and prompt them again until the
##user enters a valid number for each of the input variables.


## Make sure Deposit, Interest Rate Percentage and Number of Month are non-
##zero and positive values or issue an error message and ask for input again.


## The Goal amount can be 0 but not negative. If negative issue an error message
##and ask for input again.



##3. Convert Interest Rate Percentage inputted value to a decimal variable and then divide
##the interest rate decimal value by 12 to get a monthly interest rate. For example 0.04 /
##12 = 0.0033. This newly computed value is the Monthly Interest Rate.
        

fMonthlyInterest = fInterest / 100 / 12
iCount = 1

##4. Code a loop to execute up to the Number of Months variable value the user has supplied
##to compound the interest rate. You can choose a while or for loop.

for iCount in range (1, iMonths + 1):
    fInterestEarned = fDeposit * fMonthlyInterest
    fDeposit += fInterestEarned
    print(f"Month:\t {iCount} Account Balance is: $ {fDeposit:,.2f}") 
   
# print("code test done")
    

## Multiply the Deposit by the Monthly Interest Rate that was determined above to
##get the interest for the month.
## Add the interest for the month to the Deposit to get the new Account Balance


## Output the Month Number and the new Account Balance (formatted as
##currency) to the screen


## Repeat the loop until the number of months has been met. (this one was definetly
#  tricky to do but it was a breathe of fresh air getting it right)





##5. Code another loop to predict how many months it will take of compounding to reach your
##Goal amount. Note: You shouldn’t use a for loop because you don’t know how many
##months it will take): (honestly thank god, I enjoy "while" much more in my opinion)


## Keep track of how many times you are through the loop. This will represent the
##number of months to reach your goal.


## Use the same logic you coded in Step 4 to compute each month’s Compounded
##Savings Account balance but do not output anything at this point.

##for iList in range (1, iMonths + 1):
##    fInterestEarned = iDeposit * fMonthlyInterest
##    iDeposit += fInterestEarned
##    print(f"Month:\t {iCount} Account Balance is: $ {iDeposit:,.2f}") #i hope you know it took me forever to get this line to work
##    iMonths += 1
##    iCount += 1
iCount = 1

while iCount == 1:
    if fDeposit <= fGoal:
        fInterestEarned = fDeposit * fMonthlyInterest
        fDeposit += fInterestEarned
        iCount += 1
    else:
        print(f"It will take: {iCount} month(s) to reach the goal of $ {fGoal:,.2f}")
        break



## Compare the Compounded Savings Account to what the Goal is. Keep
##executing if the Compounded Savings Account is less than the Goal amount.


## Once you reach the Goal amount format the number of months with thousands
##separator and output the results.


##6. Make sure you use Hungarian Notation when naming the variables. (Now I know what it is)


##7. Make sure to include comments in your code. (I always do!)
 
