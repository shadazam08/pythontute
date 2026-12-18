scores = [2,45,102,4,9,12,45,90,1,0,1]

# highest Score
# highest = scores[0]
#
# for score in scores:
#     if highest <score:
#         highest = score
#
highest = max(scores)
print(f"The highest number is {highest}")

# lowest = scores[0]
# for score in scores:
#     if score < lowest:
#         lowest = score
lowest = min(scores) 
print(f"The lowest score is {lowest}")
