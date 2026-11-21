class Colors:
    GREEN = '\033[92m' #add color green to positives
    RED = '\033[91m'   #add color red to negatives
    YELLOW = '\033[93m'  #add yellow to base rate and funds
    RESET = '\033[0m'  # Resets text back to default color white

current_rate = float(input("Please enter the current USD/JPY rate: "))
funds = float(input("Please enter the amount of funds in USD: "))

print()  #empty line for spacing

print(f"----- at {current_rate+4} ------------------------> ¥{int((funds)*(current_rate+4)):,} {Colors.GREEN}+¥{int((funds)*(current_rate+4)-(funds)*(current_rate)):,} JPY {Colors.RESET}")
print(f"----- at {current_rate+3} ------------------------> ¥{int((funds)*(current_rate+3)):,} {Colors.GREEN}+¥{int((funds)*(current_rate+3)-(funds)*(current_rate)):,} JPY {Colors.RESET}")
print(f"----- at {current_rate+2} ------------------------> ¥{int((funds)*(current_rate+2)):,} {Colors.GREEN}+¥{int((funds)*(current_rate+2)-(funds)*(current_rate)):,} JPY {Colors.RESET}")
print(f"----- at {current_rate+1} ------------------------> ¥{int((funds)*(current_rate+1)):,} {Colors.GREEN}+¥{int((funds)*(current_rate+1)-(funds)*(current_rate)):,} JPY {Colors.RESET}")
print(f"{Colors.YELLOW}----- at {current_rate} ${funds:,.2f} USD converts to ¥{int((funds)*(current_rate)):,} JPY {Colors.RESET}")
print(f"----- at {current_rate-1} ------------------------> ¥{int((funds)*(current_rate-1))} {Colors.RED}¥{int((funds)*(current_rate-1))-(funds)*(current_rate):.2f} JPY {Colors.RESET}")
print(f"----- at {current_rate-2} ------------------------> ¥{int((funds)*(current_rate-2))} {Colors.RED}¥{int((funds)*(current_rate-2))-(funds)*(current_rate):.2f} JPY {Colors.RESET}")
print(f"----- at {current_rate-3} ------------------------> ¥{int((funds)*(current_rate-3))} {Colors.RED}¥{int((funds)*(current_rate-3))-(funds)*(current_rate):.2f} JPY {Colors.RESET}")
print(f"----- at {current_rate-4} ------------------------> ¥{int((funds)*(current_rate-4))} {Colors.RED}¥{int((funds)*(current_rate-4))-(funds)*(current_rate):.2f} JPY {Colors.RESET}")

#input("\nPress Enter to exit...")

