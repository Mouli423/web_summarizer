import validators,streamlit as st
from langchain_classic.prompts import PromptTemplate
from langchain_groq import ChatGroq
from langchain_classic.chains.summarize import load_summarize_chain
from langchain_community.document_loaders import UnstructuredURLLoader
from langchain_classic.text_splitter import RecursiveCharacterTextSplitter
import os
from dotenv import load_dotenv
load_dotenv()

groq_api_key=os.getenv("GROQ_API_KEY")

st.set_page_config(page_title="Summarizing Text from  website")
st.title("summarize text from any website")
st.subheader("summarize URL")



generic_url=st.text_input("URL",label_visibility="collapsed")

llm=ChatGroq(model="openai/gpt-oss-20b",groq_api_key=groq_api_key)


if st.button("Summarize the content"):

    if not generic_url.strip():
        st.error("Please provide the information to get started")
    elif not validators.url(generic_url):
        st.error("please enter a valid url. It can be any website url")
    else:
        try:
            with st.spinner("waiting..."):

                loader=UnstructuredURLLoader(urls=[generic_url],
                                                 headers={"User-Agent": "Mozilla/5.0 (Macintosh; Intel Mac OS X 13_5_1) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/116.0.0.0 Safari/537.36"})
                    
                documents=loader.load()
                textsplitter=RecursiveCharacterTextSplitter(chunk_size=2000,chunk_overlap=300)
                docs=textsplitter.split_documents(documents)


                chain=load_summarize_chain(llm=llm,chain_type='stuff')
                output_summary = chain.invoke({"input_documents": docs})

                st.write(output_summary["output_text"])


        except Exception as e:
            st.exception(f"Exception:{e}")
