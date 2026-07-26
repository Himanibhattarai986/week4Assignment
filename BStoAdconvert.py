text = """
Nepal is a beautiful country.
Nepal has Mount Everest.
Everest is the highest mountain in the world.
Many tourists visit Nepal every year to see Everest and other mountains.
Nepal is known for its mountains and natural beauty.
"""

def word_frequency(text):
    punctuation = ".,!?;:"
    for mark in punctuation:
        text = text.replace(mark, "")
    words = text.lower().split()
    frequency = {}
    for word in words:
        if word in frequency:
            frequency[word] += 1
        else:
            frequency[word] = 1
    top_three = sorted(
        frequency.items(),
        key=lambda item: item[1],
        reverse=True
    )[:3]
    return top_three
result = word_frequency(text)
print("Top 3 words:")
for word, count in result:
    print(f"{word} — {count} times")