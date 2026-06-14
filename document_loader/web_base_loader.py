from langchain_community.document_loaders import WebBaseLoader

url = "https://priceoye.pk/mobiles/tecno/tecno-spark-10c?srsltid=AfmBOop_U8NZHumiSQEr8K7vPkN99n9yKTuk1wGK_gzfxH3aNrb19GcP"
loader = WebBaseLoader(url)
docs = loader.load()

print(docs[0].page_content)
print(len(docs[0].page_content))