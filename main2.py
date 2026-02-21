# Take marks as input from user
print("Enter marks obtained in 4 subjects: ")
math = int(input("maths :"))
english = int(input("english :"))
science = int(input("science :"))
social = int(input("social :"))

# Let calculate the percentage of marks
sum = math+english+science+social
print("sum of math,english,science and social =", sum)

perc = (sum/400)*100

print(end="percentage mark = ")
print(perc)