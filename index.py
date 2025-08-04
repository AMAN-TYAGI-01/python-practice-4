# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print('*'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(i*'*')
#     i=i-1

# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+'*'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+'*'*i)
#     i=i-1


# n=int(input("enter any number"))
# i=1
# while i<=n:
#     print(' '*(n-i)+' *'*i)
#     i=i+1

# n=int(input("enter any number"))
# i=n
# while i>=1:
#     print(' '*(n-i)+' *'*i)
#     i=i-1


# n=int(input("enter any number"))
# if n%2==0:
#     print("even number")

# else:
#     print('odd number') 

# anagram

# a=input("enter any number")
# b=input("enter any number")

# str1=sorted(a)
# str2=sorted(b)
# if str1==str2:
#     print('anagram ')

# else:
#     print('not anagram')


# lcm

# x=int(input("enter any number"))
# y=int(input("enter any number"))
# max_no=max(x,y)

# while True:
#     if max_no%x==0 and max_no%y==0:
#         break
#     max_no=max_no+1
# print(max_no)

# leepyear

# year=int(input("enter any year"))

# if (year%4 ==0 and year%100!=0) or (year%400==0 and year%100==0):
#     print('leep year')

# else:
#     print('not a leep year')


# import random
# def psw():
#     n=int(input("enter psw number"))
#     character='abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ1234567890@#$%&*'
#     return ''.join(random.choice(character) for i in range(n))
# print(psw())


# n=int(input("enter any number"))
# i=1
# fact=1
# while i<=n:
#     fact=fact*i
#     i=i+1
#     print(fact)

# swaping

# x=int(input("enter any number"))
# y=int(input("enter any number"))

# temp=x
# x=y
# y=temp

# print('first number is',(x))
# print('second number is',(y))
