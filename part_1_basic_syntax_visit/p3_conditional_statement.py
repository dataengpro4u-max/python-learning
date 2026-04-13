score_str = input("Enter your score: 88")
score = int(score_str)

print(f"Score :   {score}")

if score > 80:
    print("Excelent")
elif score>70:
    print("good")
else:
    print("Need to improve")