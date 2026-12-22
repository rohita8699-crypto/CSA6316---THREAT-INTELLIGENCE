scenario = input("Enter a business scenario: ").lower()

if "bank" in scenario or "transaction" in scenario:
    print("Application Area: Banking Fraud Prevention")

elif "hospital" in scenario or "patient" in scenario:
    print("Application Area: Healthcare Data Protection")

elif "shopping" in scenario or "e-commerce" in scenario:
    print("Application Area: E-commerce Fraud Prevention")

elif "government" in scenario:
    print("Application Area: National Cybersecurity")

elif "network" in scenario:
    print("Application Area: Network Security")

else:
    print("Application Area: General Threat Intelligence")
