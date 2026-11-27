word = input("Podaj słowo: ")
list = "aeioyu"
count = 0
for letter in list:
    if letter in word:
        count += 1
print("Liczba samogłosek: ", count)
