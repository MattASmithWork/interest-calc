import numpy as np

def main():
    time = (input("Enter time unit (years, months, weeks, days): ").strip().lower())
    amount = np.float128(input("Enter the principal amount: "))
    rate = np.float128(input("Enter the interest rate (in %): "))
    amount_added = np.float128(input("Enter the amount added periodically: "))
    number_years = np.int64(input("Enter number of years to calculate: "))
    total_amount = np.float128(final_amount(amount, number_years, rate, time, amount_added))
    print(f"The final amount after compounding is: {total_amount:.2f}")

def interest_rate(amount, rate):
    return amount * (1 + (rate / 100))

def time_d(time):
    if time == 'years':
        return 1
    elif time == 'months':
        return 12
    elif time == 'weeks':
        return 52
    elif time == 'days':
        return 365
    else:
        raise ValueError("Invalid time unit")
    
def yearly_compound_interest(amount, rate, time_unit, amount_added):
    timeU = time_d(time_unit)
    if timeU == 1:
        amount = amount + amount_added
        for _ in range(12):
            amount = interest_rate(amount, rate)
    elif timeU == 12:
        for _ in range(timeU):
            amount = interest_rate(amount, rate)
            amount = amount + amount_added
    elif timeU == 52:
        for _ in range(12):
            amount = interest_rate(amount, rate)
            for _ in range(timeU//12):
                amount = amount + amount_added
    elif timeU == 365:
        for _ in range(12):
            amount = interest_rate(amount, rate)
            for _ in range(30):
                amount = amount + amount_added
    return amount
        
def final_amount(amount, number_years, rate, time, amount_added):
    for _ in range(number_years):
        amount = yearly_compound_interest(amount, rate, time, amount_added)
    return amount

if __name__ == "__main__":
    main()
            
