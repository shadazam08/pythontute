# filter(function, sequence)
seq = [1,2,3,4]

filtered_output = filter(lambda x: True if x % 2 != 0 else False, seq)
mapped_output = map(lambda x: True if x % 2 != 0 else False, seq)

print(f"Odd number in the above sequence are: "
      f" {list(filtered_output)}")
print(f"Odd number in the above sequence are: "
      f" {list(mapped_output)}")

#0BCF93