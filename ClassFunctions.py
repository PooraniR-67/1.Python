class MultiFunctions:
    def Subfields(myList):
         print("Sub-fields in AI are:")
         for subField in myList:S
             print(subField)
    
    def OddEven():
        num1 = int(input("Enter the number:"))
        if(num1 % 2 == 0):
            print(num1, "is Even number")
        else:
            print(num1, "is Odd number")

    def Elegible():
        gender = input("Your Gender: ")
        age = int(input("Your age: "))
        if((gender.upper() == "MALE" and age >= 21) or (gender.upper() == "FEMALE" and age >= 18)):
            print("Eligible")
        else:
            print("Not Eligible")

    def Percentage():
        numberOfSubjects = int(input("Enter the no. of subjects"))
        total = 0
        for i in range(numberOfSubjects):
            subject =  int(input(f"subject {i+1}: "))
            total += subject
        percentageValue = float(total) / numberOfSubjects
        print("Percentage of your 10th mark is ", percentageValue)

    def AreaOfTriangle():
        Height = int(input("Height"))
        Breadth = int(input("Breadth"))
        Area = float(Height * Breadth)/2
        print("Area of triangle: ", Area)
        
    def PerimeterOfTriangle():
        Height1 = int(input("Height1"))
        Height2 = int(input("Height2"))
        Breadth = int(input("Breadth"))
        Perimeter = Height1 + Height2 + Breadth
        print("Perimeter of triangle: ", Perimeter)

         

