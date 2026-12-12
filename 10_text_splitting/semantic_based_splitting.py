from langchain_experimental.text_splitter import SemanticChunker
from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

splitter = SemanticChunker(
    embeddings,
    breakpoint_threshold_type="percentile"
)
text = """
Machine learning is a branch of artificial intelligence that allows computers to learn from data. 
It uses algorithms to identify patterns and make predictions. Supervised learning uses labeled datasets 
to train models, while unsupervised learning discovers hidden patterns in unlabeled data.

Cricket is one of the most popular sports in the world. It is played between two teams, each consisting 
of eleven players. The game has different formats, including Test cricket, One Day Internationals, 
and Twenty20. Players use bats and balls to score runs and take wickets.

Python is a popular programming language used in software development, automation, and data science. 
It has a simple syntax and a large collection of libraries. Libraries such as NumPy, Pandas, and 
Scikit-learn make Python useful for data analysis and machine learning applications.
"""

chunks = splitter.create_documents([text])

for i, chunk in enumerate(chunks):
    print(f"\nChunk {i+1}:")
    print(chunk.page_content)