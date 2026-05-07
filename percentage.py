# take marks as input for the user
print("marks obtained in four subjects: ")
math = int(input("maths : "))
english = int(input("english : "))
science = int(input("science : "))
It = int(input("It : "))

#lets calculate the percentage of the user marks
sum= math+english+science+It
print("sum of math,english,science and It = ",sum)

perc = (sum/400)*100

print( end ="percentage mark = ")
print(perc)