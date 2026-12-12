from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.document_loaders import TextLoader


splitter = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=0
)
text='''
The morning sun came up over the quiet street, and a cool breeze moved through the trees. I made a quick cup of coffee, opened my laptop, and started answering messages before the day got busy. Steady practice builds smooth habits over time.
In 2026, more people work from home or switch between cafes, libraries, and offices. Keeping your fingers light on the home row—and slowing down before commas, hyphens, and capital letters—helps you stay accurate without tense shoulders.
Project #408 requires 12 clean drafts by 5:30 PM on Friday, with zero unverified claims. Double-check every quotation mark, parentheses set (like this), slash (wpm/cpm), and percentage (98.5%) before hitting send.
'''

chunks = splitter.split_text(text)

for i in chunks:
    print(i)