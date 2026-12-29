def cal_avg(maths,science,social,tamil,english):           
  avg=(maths+science+social+tamil+english)/5
  return avg
def grade(avg):
  if(avg>=90):
    return "The grade is A"
  elif(avg>=80):
    return "The grade is B"
  elif(avg>=70):
    return "The grade is C"
  elif(avg>=50):
    return "The grade is D"
  else:
    return "Fail"
maths=int(input("Enter maths mark"))
science=int(input("Enter science mark"))
social=int(input("Enter social mark"))
tamil=int(input("Enter tamil mark"))
english=int(input("Enter english mark"))
avg=cal_avg(maths,science,social,tamil,english)
print("Average:",avg)
print(grade(avg))
