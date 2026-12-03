# ================================
# POWER CALCULATOR
# ================================

print("=== Power Calculator ===")

# PART 1: Ask the two questions
base = int(input("Enter the base number: "))
exponent = int(input("Enter the power: "))

# PART 2: The running total
result = 1

# PART 3 + 4: The loop that multiplies
for i in range(1, exponent + 1):
    result = result * base
    print("Step", i, ":", result)

# PART 5: The answer
print(base, "to the power of", exponent, "is", result)