# For my text I chose Coraline by Neil Gaiman


import urllib.request

# Link to the Coraline text
url = "https://archive.org/stream/neilgaimancoraline1/Neil%20Gaiman%20-%20Coraline%20%281%29_djvu.txt"

# Download the text
response = urllib.request.urlopen(url)
text = response.read().decode("utf-8", errors="replace")

# Show how many characters were downloaded
print(len(text), "characters loaded")

# Explore the text

print("First 500 characters of the text:")
print(text[:500])

print("Total number of characters:", len(text))

# Look at the letters in the book title

for letter in "coraline":
    print(letter)

# Work with the title Coraline

title = "Coraline"

print("Book title:", title)
print("First three letters:", title[:3])
print("Last three letters:", title[-3:])
print("Title in uppercase:", title.upper())


!pip install wordcloud matplotlib


# Import libraries for the word cloud

import matplotlib.pyplot as plt
from wordcloud import WordCloud, STOPWORDS

# Remove common words from the word cloud

stopwords = set(STOPWORDS)

stopwords.update([
    "gutenberg",
    "ebook",
    "chapter",
    "illustration",
    "internet",
    "archive",
    "org"
])


# Generate the word cloud

wordcloud = WordCloud(
    width=1000,
    height=600,
    background_color="white",
    stopwords=stopwords
).generate(text)

# Display the word cloud

plt.figure(figsize=(12, 7))
plt.imshow(wordcloud, interpolation="bilinear")
plt.axis("off")
plt.title("Coraline Word Cloud")
plt.show()


