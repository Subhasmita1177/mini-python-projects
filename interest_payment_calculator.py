def payment():
    print("===THIS IS A MONTHLY PAYMENT LOAN CALCULATOR===")
    print("")

    principal = float(input("Enter your Loan amount: "))
    apr = float(input("Enter your annual interest rate: ")) #Annual Percentage Rate
    year = int(input("Enter the years: "))

    monthly_interest_rate = apr / 1200
    no_of_months = year *12
    monthly_payment = principal * monthly_interest_rate / (1 - (1 + monthly_interest_rate) ** (-no_of_months))

    print("The monthly payment for this loan is: %.2f " % monthly_payment)

payment()