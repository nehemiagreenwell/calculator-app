# Simple calculator app
# Developed by Nehemia Greenwell

# App functions
def add(x,y):
    return x+y


def sub(x,y):
   return  x-y
    
def mult(x,y):
    return x*y

def div(x,y):
    try:
      res = x/y
      return res
    except:
      if y == 0:
        return "Error: Division by zero"

def take_ops():
      nums = []
      num = int(input(f"Enter first number: "))
      nums.append(num)
      num2  = int(input(f"Enter second number: "))
      nums.append(num2)
      return nums

def welcome():
    print("Welcome to Kalu!")
    print("Report bugs at: https://bugs.kalu.com")
    
welcome()

#Menu Loop
while True:
    print("\n1.Addition")
    print("2.Subtraction")
    print("3.Multiplication")
    print("4.Division")
    print("5.Exit")
    
    choice = input(f"Please select operator(1-5): ")
    if choice == "1":
      nums = take_ops()
      print(f"The sum of {nums[0]} and {nums[1]} is ", add(nums[0], nums[1]))
    elif choice == "2":
      nums = take_ops()
      print(f"The difference between {nums[0]} and {nums[1]} is ", sub(nums[0],nums[1]))
    elif choice == "3":
      nums = take_ops()
      print(f"The product of {nums[0]} and {nums[1]} is ",mult(nums[0],nums[1]))
    elif choice == "4":
      nums = take_ops()
      print(f"The quotient of {nums[0]} and {nums[1]} is ", div(nums[0],nums[1]))
    elif choice == "5":
      print("Saved. Exiting...")
      break

      
      