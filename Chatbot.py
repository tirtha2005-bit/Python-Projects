import time
import random
import pyautogui


comments = [
    "lol xd",
    "lololololo ",
    "BLA bla vla",

]

print("Starting") 
for i in range(5, 0, -1):
    print(f"{i}...")
    time.sleep(1)
print("Starting to coment : ")

total_comment = 500 

for i in range(total_comment):
    comment = random.choice(comments)
    
    pyautogui.typewrite(comment)
    pyautogui.press('enter')
    print(f"Comment #{i+1} posted: {comment}")
    
    time.sleep(random.uniform(1,2))

print("Done")