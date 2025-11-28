def odd_series(a):
# If even, use a-1 (nearest odd number)
    count = a if a % 2 != 0 else a - 1

# Generate and print the odd numbers
    print(", ".join(str(2*i - 1) for i in range(1, count + 1)))

# (same as your output examples)
odd_series(1)
odd_series(2)  
odd_series(3)  
odd_series(4)  
odd_series(5)  
odd_series(6)  
