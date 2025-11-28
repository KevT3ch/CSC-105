# Hello Prof. C! This is my Grade Analyzer Code.
# I can already tell that this one is going to be a
# very tedious process, so I am not sure how well I
# can do in terms of simplifying and removing redundancies.
# I will certainly try my best! - KS


#You will be creating a Python program that allows for the numeric entry of a 4 test scores. You
#will compute the test average and determine a letter grade. You also need to code logic to Drop
#the Lowest grade and average the other 3 test grades. Code a Python program that does

print("Welcome to Kevin's Grade Analyzer!!!")

#1. Prompt for the person’s name that the Grade Analyzer is for and store in a variable.

sUsername = str(input("Welcome! What is your name? "))

#2. Prompt the user to for a person’s 4 test scores. Only whole numbers should be accepted.

print("In the next four prompts, please provide whole numbers only.")
iScore1 = int(input("Test Score 1: "))
iScore2 = int(input("Test Score 2: "))
iScore3 = int(input("Test Score 3: "))
iScore4 = int(input("Test Score 4: "))


#3. Prompt the user asking if the Lowest Grade should be determined and dropped from the
#calculation.

sDropGrade = str(input("Do you wish to Drop the Lowest Grade Y OR N? "))


#4. Code a Python if statement to make sure each of the 4 test scores is not less than zero. If
#you find 1 or more negative test scores write this message out to the screen: Test scores
#must be greater than 0. Code the Python exit() function or raise SystemExit to stop the
#program and do nothing more.

if (iScore1 < 0) or (iScore2 < 0) or (iScore3 < 0) or (iScore4 < 0):
    print("Test scores must be greater than 0. Sorry, pal!")
    raise SystemExit

#5. Code a Python if statement to make sure the Drop Lowest input equals Y or N. If a value
#other than Y or N is typed in write this message out to the screen: Enter Y or N to Drop
#the Lowest Grade. Enter Y or N to Drop the Lowest Grade. Code use the Python exit()
#function or raise SystemExit to stop the program and do nothing more.

# The code below in red USED to be in the very beginning of the IF sequences,
# however for some reason even if i put Y as a response, it would end the code.
# it works now that I moved it to the very end! With some rewording of course.


#if (sDropGrade != "Y") or (sDropGrade != "N"):
#    print("Enter Y or N to Drop the Lowest Grade.")
#    raise SystemExit
#else:


# There has got to be a way to make this more simple than how I have it. Because
# I don't need to output what the test results are, I can get away with setting
# whatever the lowest score is to a 0, so all situations will go to 1 formula
# at the end.

if (sDropGrade == "Y"):
    if iScore1 < iScore2 and iScore1 < iScore3 and iScore1 < iScore4:
        iScore1 = 0
    elif iScore2 < iScore1 and iScore2 < iScore3 and iScore2 < iScore4:
        iScore2 = 0
    elif iScore3 < iScore1 and iScore3 < iScore2 and iScore3 < iScore4:
        iScore3 = 0
    elif iScore4 < iScore1 and iScore4 < iScore2 and iScore4 < iScore3:
        iScore4 = 0
    fGradeAvg = (iScore1 + iScore2 + iScore3 + iScore4)/3


elif sDropGrade == "N":
     fGradeAvg = (iScore1 + iScore2 + iScore3 + iScore4)/4

elif (sDropGrade != "Y") or (sDropGrade != "N"):
     print("Enter Y or N to Drop the Lowest Grade.")
     raise SystemExit


#6. Code a Python if/else statement using the entered Drop Lowest value.

#You can NOT use
#the Python min() function and you can NOT use Python lists to find the lowest grade
#and/or grade average calculation!!!

# Drop Lowest = Y code Python if/elif/else statements to determine which of the 4
#test scores is the lowest and average the other 3. For example if Test 3 is the
#lowest you should compute the average as (Test 1 + Test 2 + Test 4) / 3



#if sDropGrade == "Y":
#    if iScore1 < iScore2 and iScore1 < iScore3 and iScore1 < iScore4:
#       iScore1 = 0
#    elif iScore2 < iScore1 and iScore2 < iScore3 and iScore2 < iScore4:
#        iScore2 = 0
#    elif iScore3 < iScore1 and iScore3 < iScore2 and iScore3 < iScore4:
#        iScore3 = 0
#    elif iScore4 < iScore1 and iScore4 < iScore2 and iScore4 < iScore3:
#        iScore4 = 0
#    fGradeAvg = (iScore1 + iScore2 + iScore3 + iScore4)/3
#else:
#    fGradeAvg = (iScore1 + iScore2 + iScore3 + iScore4)/4


# Drop Lowest = N average all 4 test scores


#7. Make sure the Average is a float data type to have a decimals in the average such as 78.5


#8. Write Python if/elif/else statements to determine the test average’s letter grade value. If
#the computed average is:

if fGradeAvg >= 97:
    sLetterGrade = "A+"
elif fGradeAvg >= 94 and fGradeAvg <= 96.9:
    sLetterGrade = "A"
elif fGradeAvg >= 90 and fGradeAvg <= 93.9:
    sLetterGrade = "A-"
elif fGradeAvg >= 87 and fGradeAvg <= 89.9:
    sLetterGrade = "B+"
elif fGradeAvg >= 84 and fGradeAvg <= 86.9:
    sLetterGrade = "B"
elif fGradeAvg >= 80 and fGradeAvg <= 83.9:
    sLetterGrade = "B-"
elif fGradeAvg >= 77 and fGradeAvg <= 79.9:
    sLetterGrade = "C+"
elif fGradeAvg >= 74 and fGradeAvg <= 76.9:
    sLetterGrade = "C"
elif fGradeAvg >= 70 and fGradeAvg <= 73.9:
    sLetterGrade = "C-"
elif fGradeAvg >= 67 and fGradeAvg <= 69.9:
    sLetterGrade = "D+"
elif fGradeAvg >= 64 and fGradeAvg <= 66.9:
    sLetterGrade = "D"
elif fGradeAvg >= 60 and fGradeAvg <= 63.9:
    sLetterGrade = "D-"
elif fGradeAvg <= 59.9:
    sLetterGrade = "F, might want to whip back out the textbook."
    
#97.0 or greater A+
#94.0 to 96.9 A
#90.0 to 93.9 A-
#87.0 to 89.9 B+
#84.0 to 86.9 B
#80.0 to 83.9 B-
#77.0 to 79.9 C+
#74.0 to 76.9 C
#70.0 to 73.9 C-
#67.0 to 69.9 D+
#64.0 to 66.9 D
#60.0 to 63.9 D-
#59.9 or less F

#9. For maximum points make sure you pick the best data type for each variable.


#10. For maximum points make sure you code the most efficient in terms of execution Python
#if logical statements. (i really want to use the walrus but i have no idea how it could work in this code)


#11. Make sure you use Hungarian Notation when naming the variables. (still dont know what that is haha)


#12. Make sure to include comments in your code. (there's plenty!)


#13. Output the Person’s Name, calculated Average and Letter Grade

print(sUsername, "your test average is: ", str(fGradeAvg))
print("Letter grade for the test is: ", str(sLetterGrade))

#14. Format the output to 1 decimal position.


#15. Make sure you code it as efficiently as possible to maximize your grade. Efficiency
#in terms of program execution and conciseness of the written code.

#again, no idea how mine fairs up to what the correct code is, but I am definetely interested
#in learning what I missed! Maybe how to sneak in a walrus? - KS


