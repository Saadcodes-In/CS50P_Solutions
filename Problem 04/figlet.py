# Importing all libraries needed
from pyfiglet import Figlet
import random
import sys

# Setting the func to a variable for simplicity
figlet = Figlet()

# Checking for Errors
if len(sys.argv) == 1:
    figlet.setFont(font = random.choice( figlet.getFonts()))
    
elif len(sys.argv)== 3 and sys.argv[1] in ['-f' , '--font']:
     if sys.argv[2] in figlet.getFonts():
        figlet.setFont(font = sys.argv[2])

     else:
         sys.exit("Invalid font name")

else:
        sys.exit("Invalid Usage")

words = input("Input:")

print(figlet.renderText(words))
    
    
    




