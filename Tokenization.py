import nltk
nltk.download('punkt_tab')
from nltk.tokenize import sent_tokenize

text = "Hello everyone. Welcome to GeeksforGeeks. You are studying NLP article.Hello everyone. Welcome to GeeksforGeeks. You are studying NLP article.Hello everyone. Welcome to GeeksforGeeks. You are studying NLP article."
sent_tokenize(text)

from nltk.tokenize import word_tokenize

text = "Hello everyone. Welcome to GeeksforGeeks."
word_tokenize(text)


from nltk.tokenize import TreebankWordTokenizer

tokenizer = TreebankWordTokenizer()
tokenizer.tokenize(text)

from nltk.tokenize import WordPunctTokenizer

tokenizer = WordPunctTokenizer()
tokenizer.tokenize("Let's see how it's working.")

from textblob import TextBlob
text=TextBlob("i havv good spellinn")
corrected_text=text.correct()
print(corrected_text)

from nltk.stem import PorterStemmer

stemmer = PorterStemmer()
words = ["running", "runs", "runner", "arguing", "studies"]

stems = [stemmer.stem(word) for word in words]
print(stems)
