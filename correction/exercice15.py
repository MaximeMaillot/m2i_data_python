for i in range (1,101):
  if i % 3 == 0 and i % 5 == 0:
    print("FizzBuzz")
  elif i % 3 == 0:
    print("Fizz")
  elif i % 5 == 0:
    print("Buzz")
  else:
    print(i)

# option 2 

nb = 0
fizz = ""
buzz = ""
for i in range (1, 101) :
    fizz = "Fizz" if i % 3 == 0 else ""
    buzz = "Buzz" if i % 5 == 0 else ""
    print(i) if fizz == "" and buzz == "" else print (fizz+buzz)