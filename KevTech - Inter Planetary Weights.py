# Hello Prof. C! This is my Planetary Weights Code! I will try my best.

#1. Declare Named Constants for each of the planet Surface Gravity Factors. Make sure
#   you name them per the suggested rule in the book.
#2. Prompt the user for a Name and their Earth Weight
#3. Convert the entered Weight to the appropriate numeric data type that can store decimal
#   points
#4. Multiple the Earth Weight by each of the planet’s Surface Gravity Factor
#5. Refer to the sample output below and make sure you include the following requirements:
# Output the inputted name and make sure the words Solar System’s includes the
#   single quote
# Make sure all the computed planet weights are lined up exactly in the sample
#   output
# The outputted weight needs to take up 10 positions with 2 decimal points.
# Test with 70.5 to make sure code works. Then try your own weight.
#6. Use comments to document your code
#7. Put s prefixes in front of variables that contain string values and i prefix for variables that
#   contain integer numbers and f for floating numbers.
#8. You can NOT use things we have NOT covered in class yet such as: Python loops or
#   iterative data types t (lists, tuples, dictionaries, sets, Data Classes, etc).


# Named Constants! I use 'Grav' because it's quicker and a gaming term I say a lot when I play "OverWatch".

MercuryGrav = 0.38
VenusGrav = 0.91
MoonGrav = 0.165
MarsGrav = 0.38
JupiterGrav = 2.34
SaturnGrav = 0.93
UranusGrav = 0.92
NeptuneGrav = 1.12
PlutoGrav = 0.066


# INPUT i'm not sure what to comment for this

print("Welcome to Kevin's Inter Planetary Weights Calculator!")

sInputName = input("What is your name? ")
sInputWeight = input("What is your current weight?(Don't lie to me now!) ")

#

# CONVERT fairly confident it's a float

fEarthWeight = float(sInputWeight)

#

# CALCULATE (I use "W" to shorted Weight)

fFinalMercuryW = fEarthWeight * MercuryGrav

fFinalVenusW = fEarthWeight * VenusGrav

fFinalMoonW = fEarthWeight * MoonGrav

fFinalMarsW = fEarthWeight * MarsGrav

fFinalJupiterW = fEarthWeight * JupiterGrav

fFinalSaturnW = fEarthWeight * SaturnGrav

fFinalUranusW = fEarthWeight * UranusGrav

fFinalNeptuneW = fEarthWeight * NeptuneGrav

fFinalPlutoW = fEarthWeight * PlutoGrav

#

# OUTPUT i used a loooooooooooooooot of copy and paste

print(" ")
print("Alright! Here we go!")
print(sInputName + ", Here is your weight in other planets!")
print(" ")
print('{:20}'.format("Weight on Mercury:"), format(fFinalMercuryW, "10.2f"))
print('{:20}'.format("Weight on Venus:"), format(fFinalVenusW, "10.2f"))
print('{:20}'.format("Weight on Moon:"), format(fFinalMoonW, "10.2f"))
print('{:20}'.format("Weight on Mars:"), format(fFinalMarsW, "10.2f"))
print('{:20}'.format("Weight on Jupiter:"), format(fFinalJupiterW, "10.2f"))
print('{:20}'.format("Weight on Saturn:"), format(fFinalSaturnW, "10.2f"))
print('{:20}'.format("Weight on Uranus:"), format(fFinalUranusW, "10.2f"))
print('{:20}'.format("Weight on Neptune:"), format(fFinalNeptuneW, "10.2f"))
print('{:20}'.format("Weight on Pluto:"), format(fFinalPlutoW, "10.2f"))
print("Thanks for trusting my code! -Kevin S")
#
#

