class Calculator:

    def add(self, num1, num2):
       return num1 + num2

    def subtract(self, num1, num2):
       return num1 - num2

    def multiply( self, num1, num2):
       return num1*num2

    def divide(self, num1, num2):

      if num2 == 0:
         return f"Can not divide by 0"
    
      return num1/num2
    


    def Menu(self):

        print("="*40)
        print("Calculator")
        print("="*40)
        print("List of Options: ")
        print("1. press for Add")
        print("2. press for Subtract")
        print("3. press for Multiply")
        print("4. press for Divide")
        print("5. press for Exit")
        print("="*40)

    
    def run(self):

        while True:
          
          self.Menu()

          choice = input("Enter your option: ")

          if choice == "5":
             break
          
          if choice not in ['1', '2', '3', '4', '5']:
             print("Invalid Option")
             continue


          try:
             num1 = int(input("Enter number 1: "))
             num2 = int(input("Enter number 2: "))
          except ValueError:
             print("The value is not Allowed")
             continue
          

          if choice == "1":
             print(f"The addition result: {num1} + {num2} = {int(self.add(num1, num2))}")
    
          elif choice == "2":
             print(f"The subtraction result: {num1} - {num2} = {(self.subtract(num1, num2))}")
    
    
          elif choice == "3":
             print(f"The multiplication result: {num1} * {num2} = {(self.multiply(num1, num2))}")
    
    
          elif choice == "4":
            print(f"The Divison result: {num1} / {num2} = {(self.divide(num1, num2))}")
        
         
        

   

calc = Calculator()

calc.run()






