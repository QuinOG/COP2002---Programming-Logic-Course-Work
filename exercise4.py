# Quinlan Davis
# Professor Corbin
# COP2002
# 27 September 2024
# User Input

def main():
    print("-----------------------------")
    print("Python Income Tax Calculator")
    print("-----------------------------")
    print("")

    # add support for selecting a filing status
    #
    #userFiling = input("Please Enter Your Filing Status (Formatted as: Single / MFJ / MFS / HOH): ")

    try:
        userIncome = float(input("Please Enter Your Annual Income: "))
    except ValueError:
        print("Please enter only numbers (Exclude any commas or $ signs) ")
        return

    if userIncome <= 11_600:
        taxBracket = 0.10
        taxLiability = userIncome * taxBracket
    elif userIncome > 11_600 and userIncome < 47_151:
        taxBracket = 0.12
        taxLiability = userIncome * taxBracket
    elif userIncome > 47_150 and userIncome < 100_526:
        taxBracket = 0.22
        taxLiability = userIncome * taxBracket
    elif userIncome > 100_525 and userIncome < 191_951:
        taxBracket = 0.24
        taxLiability = userIncome * taxBracket
    elif userIncome > 191_950 and userIncome < 243_726:
        taxBracket = 0.32
        taxLiability = userIncome * taxBracket
    elif userIncome > 243_725 and userIncome < 609_351:
        taxBracket = 0.35
        taxLiability = userIncome * taxBracket
    elif userIncome > 609_350:
        taxBracket = 0.37
        taxLiability = userIncome * taxBracket
    else:
        print("Something went wrong, please try another value")

    print(f"\n--------======[ YOUR TAX REPORT ]======--------\n\nYou Entered an Estimated Income of: ${userIncome:,.2f}\nTaxed at a Flat Rate of: {taxBracket*100}%\nYour Estimated Tax Liability is: ${taxLiability:,.2f}\n\n--------======[      2024       ]======--------\n")

if (__name__=="__main__"):
    main()