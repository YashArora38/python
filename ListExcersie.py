number =[1,-4,6,-7,8,-10,15,-98]
print("average : ")
total=0;
for num in number:
  total=total+num

print(total/len(number))

numberTwo=[1,45,74,65,7,84,12,36]

maxNumber=numberTwo[0];
secondMax=numberTwo[0];
index=0;
indexSecond=0;
# for i in range(len(number)):
#   if(number[i]>maxNumber):
#     maxNumber=number[i]
#     index=i
# for i in range(len(number)):
#   if(number[i]<maxNumber and number[i]>secondMax):
#     secondMax=number[i]
#     indexSecond=i
#
#  more better : 

for i in range(len(numberTwo)):
  if(numberTwo[i]>maxNumber):
    secondMax=maxNumber
    maxNumber=numberTwo[i]
  elif(numberTwo[i]>secondMax ):
    secondMax=numberTwo[i]

print(f"your max number is {maxNumber} ")
print(f"Your second max number is {secondMax}")

values=[1,4,8,7,9,6,3]
for i in range(len(values)):
  if(values[i]<values[i-1]):
    continue
  else:
    print("unsorted")
    break
