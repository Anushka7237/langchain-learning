from langchain_text_splitters import CharacterTextSplitter
from langchain_community.document_loaders import TextLoader


splitter = CharacterTextSplitter(
    separator=" ",
    chunk_size=100,
    chunk_overlap=0
)

loader=TextLoader('cricket.txt',encoding='utf-8')
docs = loader.load()
text=docs[0].page_content
chunks = splitter.split_text(text)

for i in chunks:
    print(i)