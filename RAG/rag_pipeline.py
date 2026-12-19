
from langchain_groq import ChatGroq
from PyPDF2 import PdfReader
import chromadb
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter

load_dotenv()

llm = ChatGroq(model="openai/gpt-oss-120b")


def load_pdf(filename):
    reader = PdfReader(filename)
    text = ''
    for page in reader.pages:
        text = text + (page.extract_text() or '')

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    chunks = splitter.split_text(text)

    client = chromadb.Client()
    collection = client.get_or_create_collection(filename.split('.')[0])

    collection.add(
        documents=chunks,
        ids=['c' + str(i) for i in range(len(chunks))]
    )

    return collection


def get_answer(question, collection):
    result = collection.query(query_texts=[question], n_results=2)
    context = result['documents'][0]

    prompt = '''
    I will provide you question and the context which may have answer of given question.
    You have to generate answer in 2 lines with respect to given context. If you dont find answer in given context, just reply "Answer Not found in given context".
    question:{}
    context:{}
    '''.format(question, context)

    # along with chunks we also need to provide previous msgs as context
    result = llm.invoke(prompt)

    answer = result.content

    print(answer, context)

    return answer, context
