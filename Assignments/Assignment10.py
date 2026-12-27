s = "a classroom has 20 tables, 25 chairs, 2 blackboard, 3 duster."
t = s.split(" ")
sumN  = 0
countwords = 0
for i in  t :
    if i.isdigit() == True:
        sumN = sumN + int(i)
    else:
        countwords = countwords  + 1
print(f"String is --- {s}\n")
print("sum and Count Number of words in string\n")
print(f"Sum of numbers -- {sumN}\n")
print(f"CountWords -- {countwords}\n")