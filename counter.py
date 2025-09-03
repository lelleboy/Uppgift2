from collections import Counter
import os 

os.system('cls')

<<<<<<< HEAD
Values = [1,4,6,4,8]
=======
values = [1, 4, 6, 4, 8]   #lista
>>>>>>> eb3ddf06ddacef72d9aa8f16f2cf920b9106c0d5

most_common_numbers = Counter(Values)

most_common = most_common_numbers.most_common(1)[0]

print("mest vanlig:", most_common[0])
print("hur många av den mesta vanliga:", most_common)

letters = "abcbadfbcb"
most_common_letters = Counter(letters)
flest_bokstäver = most_common_letters.most_common(1)[0]


print("mest vanlig:", flest_bokstäver[0])
print("hur många av den mesta vanliga:", flest_bokstäver)

