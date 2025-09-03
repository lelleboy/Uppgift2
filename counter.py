from collections import Counter
import os 

os.system('cls')


Values = [1,4,6,4,8]

values = [1, 4, 6, 4, 8]   #lista


most_common_numbers = Counter(Values)

most_common = most_common_numbers.most_common(1)[0]

print("mest vanlig:", most_common[0])
print("hur många av den mesta vanliga:", most_common)

letters = "abcbadfbcb"
most_common_letters = Counter(letters)
flest_bokstäver = most_common_letters.most_common(1)[0]


print("mest vanlig:", flest_bokstäver[0])
print("hur många av den mesta vanliga:", flest_bokstäver)

