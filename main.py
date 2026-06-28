age = " "

age = int(input(" enter your age: ") )

if age > 12:
  message ="you have  been a teenager."

else:
  message=" you havenot been a teenager yet."

print(message)

#import keyword
#print(keyword.softkwlist)

name =input(" enter your name")

fl,*rest=name

print("your name starts with fl",fl)