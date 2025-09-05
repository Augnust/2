from collections import Counter
import os
import csv

file = ('sales_data.csv')


os.system('cls')

<<<<<<< HEAD
=======
values = [1, 4, 6, 4, 8]   #lista
>>>>>>> eb3ddf06ddacef72d9aa8f16f2cf920b9106c0d5

most_common_numbers = Counter(values)

most_common = most_common_numbers.most_common(1)[0]

print("mest vanlig:", most_common[0])
print("hur många av den mest vanliga:", most_common[1])

most_common_letters = counter(letters)
most_common_letters = Counter("abcbadfbcb").most_common(3)[0]
print(most_common_letters)
