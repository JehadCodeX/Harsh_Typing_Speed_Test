import string
import time
import random

letter_per_word = [1, 2, 3, 4, 5, 6, 7]
current_word_leng = 0
current_leng = random.choice(letter_per_word)
correct_count = 0
display = True

text = ""

for _ in range(100):
    text += random.choice(string.ascii_lowercase)
    current_word_leng += 1
    if current_word_leng == current_leng:
        current_word_leng = 0
        text += " "
        current_leng = random.choice(letter_per_word)

print(text)

start_challenge = input("press Enter to start")
start = time.time()

main_input = input()

end = time.time()

word_count = text.split()
word_write = main_input.split()

if len(word_write) != len(word_count):
    print("⚠️ You haven't written the correct number of words!")
    display = False

for i in range(min(len(word_count), len(word_write))):
    if word_write[i] == word_count[i]:
        correct_count += 1
final_time = end - start
if display:
    print(f"Correct words: {correct_count} out of {len(word_count)}")
    print(f"wpm: {(correct_count/final_time)*60}")
    print(f"time taken: {final_time:.2f}")
    print(f"Typing accuracy: {(correct_count/len(word_count))*100}")
