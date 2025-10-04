import os
from langchain.prompts import PromptTemplate
from langchain.chains import LLMChain,SequentialChain
# from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_community.chat_models import ChatOllama


os.environ['GOOGLE_API_KEY'] ='Key'

# llm = ChatGoogleGenerativeAI(model= 'gemini-1.5-flash',temperature=0.7)
llm = ChatOllama(model="llama3:8b", temperature=0.6)

def name_gen(gender,ethnicity):
    prompt_name = PromptTemplate(
        input_variables=[['gender'],['ethnicity']],
        template='''
        Please suggest 12 unique and beautiful baby names for a {gender} of {ethnicity} origin.
        The names should be varied in style and sound.Its should only contain of {ethnicity} names only.
        Return the names as a single string, with each name separated by a comma and dosent need the mensioned line at the first"**Here are 12 unique and beautiful baby names for a {gender} of {ethnicity} origin: **" 
        Output the names as per the given exaple which is the name then the meaning in the bracket
        Example : Name (meaning) ,also dont give the text "and the meanings may vary depending on the context and cultural background." and "Note: These names are traditional Chinese names**"
        Only give the list of the names and meaning dosent need any other text or description or suggesions of questions '''
        )
    chain = LLMChain(
        llm=llm ,
        prompt= prompt_name,
        verbose=True
    )
    response = chain.invoke({'gender': gender, 'ethnicity': ethnicity})
    return response
