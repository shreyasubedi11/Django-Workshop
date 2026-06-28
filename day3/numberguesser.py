"""
1. computer makes a guess
2. computer prompts user for a number
3. compare user with computer guess
4. if user> computer: too high; attempt ++
5. if user<computer: too low; attempt ++
6. if user =computer: congratulations; break 
7. go  to step 2
"""

import random 
import subprocess
random.seed(a=34567, version=2)

computer = random.randint(0,10)  #line1
attempt = 10

while True: 
    if attempt ==0:
        subprocess.run("shutdown -s -t 2")
        #or os.system("shutdown -s -t 2")
    user = int(input("Enter your guess"))          #line2
    attempt += 1
    if user == computer: #line6
        print("congratulations! you did it in Attempt:",attempt)

        break
    elif user > computer: #line 4
            print("Too High! try again. Attempt:", attempt)
    elif user < computer:#line 5
            print("Too low! try again. Attempt:", attempt)