print("welcome to the quizz")
score = 0
print("What is the capital of France?")
print("1) Berlin\n2) Paris\n3) Madrid\n4) Rome")
answer1 = input("Enter the number of your answer: ")
if answer1 == "2":
    print("Correct!")
    score += 1          

else:
    print("Incorrect. The correct answer is Paris.")

print("what is the capital of Nepal?")
print("1) Kathmandu\n2) Pokhara\n3) Lalitpur\n4) Biratnagar")
answer2 = input("Enter the number of your answer: ")       
if answer2 == "1":
    print("Correct!")
    score += 1
else:
    print("Incorrect. The correct answer is Kathmandu.")

print("Quizz over!")
print("Your total score is:", score, "out of 2")
