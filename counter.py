from collections import Counter
<<<<<<< HEAD
import os 

os.system('cls')

Values = [1,4,6,4,8]

most_common_numbers = Counter(Values)

most_common = most_common_numbers.most_common(1)[0]

print("mest vanlig:", most_common[0])
print("hur många av den mesta vanliga:", most_common)

letters = "abcbadfbcb"
most_common_letters = Counter(letters)
flest_bokstäver = most_common_letters.most_common(1)[0]


print("mest vanlig:", flest_bokstäver[0])
print("hur många av den mesta vanliga:", flest_bokstäver)

=======
import os

os.system('cls')

values = [1, 4, 6, 4, 8]  #lista

most_common_numbers = Counter(values)

most_common = most_common_numbers.most_common(1)[0]

print("mest vanlig:", most_common[0])
print("hur många av den mest vanliga:", most_common[1])


most_common_letters = Counter("abcbadfbcb").most_common(3)
print(most_common_letters)
>>>>>>> 8593ac62cfb9f0083fbc5b0710856eba956582f6
