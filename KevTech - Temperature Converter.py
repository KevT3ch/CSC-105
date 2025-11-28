# Hello Prof. C! This is my attempt at the Temperature Converter!
# I am a little worried on the "optimization" part of the code,
# as I do tend to enjoy being very tedious with instructions. The
# ifs and elifs are the most confusing part for me, aside from the
# format(,.2) nonsense. I prefer to do it the long way.
# It makes me more confident in my code. Nevertheless, I will do
# my best to shorten the code to the best of my ability.


# C Python Professor Brian Candido Coding Assignment
#1
#Code Temperature Converter
#You will be creating a Python program that allows for the numeric entry of a temperature. You
#will code some calculations and logical statements to convert temperatures between Celsius and
#Fahrenheit.


#NAMED CONSTANTS!!!

#Code a Python program that does the following:

# Write out a welcome message with your name contained in the message.

print("Welcome to the Temperature Coverter!")
print("Brought to you by Kevin S.")


# Make sure you use Hungarian Notation. (I don't know what Hungarian Notation is.)


# Prompt the user for a temperature. Real numbers are possible such as 68.5 or 39.

fUserTemp = float(input("Please input your temperature of choice: "))

# Prompt the user to ask if the temperature that was entered is F or f for Fahrenheit or C or
# c for Celsius

sTempType = str(input("Is that temperature in Farenheit or Celsius?(F or C respectively): "))

# If the user enters something other than F or C issue this message “Enter a F or C” and
#end the program.

if sTempType == "F" or sTempType == "f":
    if fUserTemp > 212:
        print("Sorry, the Temp cannot be > 212")
    else:
        fCelsiusFinal = (5.0 / 9) * (fUserTemp - 32)
    # print("The Celcius equivalent is: " + format(fCelsiusFinal, ".1f"))
        print(f"The Celcius equivalent is: {fCelsiusFinal:.1f}")
        

# The code beneath this was giving me constant (syntax errors) but not highlighting where.
# It would only highlight the "Elif" part but no matter what I changed it didn't do anything.
# I tried deleting the whole elif part while keeping the very end of the code, it fixed other
# errors, all being to do with ")". After adding the code back line by line, it finally told me
# that 1 line of code was missing a ) at the end. Talk about troubleshooting!

elif (sTempType == "C" or sTempType == "c"):
    if fUserTemp > 100:
        print("Sorry, the Temp cannot be >100.")
    else:
        fFarenheitFinal = ((9.0 / 5.0) * fUserTemp) + 32
      # print("The Farenheit equivalent is: " + format(fFarenheitFinal, ".1f"))
        print(f"The Farenheit equivalent is {fFarenheitFinal:.1f}")
else:
    print("You must input 'F' or 'C'.")
    raise SystemExit


# This is the best I can do to shorten it!


# If the user entered F or f for Fahrenheit do the following to convert the temperature to
#Celsius:
#   o If the entered Fahrenheit temperature is greater than 212 issue this error message: “Temp can not
#   be > 212” and do nothing more.
#   o If temp is not greater do this calculation: Celsius = (5.0 / 9) * (USER ENTERED TEMP – 32)
#   o Output “The Celsius equivalent is:” and the calculated Celsius to the screen rounded to 1 decimal
#   point.

# If the user entered C or c for Celsius do the following to convert the temperature to
#Fahrenheit:
#   o If the entered Celsius temperature is greater than 100 issue this error message: “Temp can not be
#   > 100” and do nothing more.
#   o If temp is not greater do this calculation: Fahrenheit = ((9.0 / 5.0) * USER ENTERED TEMP )
#   + 32
#   o Output “The Fahrenheit equivalent is:” and the calculated Fahrenheit to the screen rounded to 1
#   decimal point.

# Format with 1 decimal point

# To earn maximum points make sure write the most efficient code as possible. This
#means try to write concise and code with less redundancy.
