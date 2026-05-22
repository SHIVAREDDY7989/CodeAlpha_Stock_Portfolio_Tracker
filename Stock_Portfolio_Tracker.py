stocksLst = {
    "MS": 180.00,
    "TSLA": 250.00,
    "GGLE": 195.00,
    "TATA": 185.00,
    "TCS": 330.00,
    "ORACLE": 350.00,
    "AMZN": 380.00
}

tot = 0.0
lst = []
print(f"Available stocks to track: {', '.join(stocksLst.keys())}")

while True:
    StackName = input("Enter stock name (or 'done'): ").upper()
    
    if StackName == 'DONE':
        break
        
    if StackName not in stocksLst:
        print("Sorry, that stock is not available. Try again.")
        continue
        
    try:
        qty = float(input(f"How many shares of {StackName} do you want? "))
    except ValueError:
        print("Please enter a valid number for shares.")
        continue

    Stockprc = stocksLst[StackName]
    Amt = Stockprc * qty
    tot += Amt
    
    lst.append(f"{qty} shares of {StackName} is ${Stockprc} = ${Amt:.2f}")
    print(f"Current total Amount : ${tot:.2f}\n")

for item in lst:
    print(item)
print("------------------------------")
print(f"Total Amount : ${tot:.2f}")
print("------------------------------")

sc = input("\nWould you like to save this to a file? (y/n): ").lower()
if sc == 'y':
    with open("Report.txt", "w") as f:
        f.write("=== Report ===\n")
        for item in lst:
            f.write(item + "\n")
        f.write("------------------------------\n")
        f.write(f"Total Amount : ${tot:.2f}\n")
    print("Successfully saved to 'Report.txt'.")