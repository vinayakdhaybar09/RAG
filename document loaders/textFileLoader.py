from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import CharacterTextSplitter

splitters = CharacterTextSplitter(
    separator="",
    chunk_size = 10,
    chunk_overlap=1,
)

data = TextLoader("document loaders/notes.txt")

docs = data.load()

chunks = splitters.split_documents(docs)

print("docs", docs)

print("chunks", chunks)

for i in chunks:
    print(i.page_content)