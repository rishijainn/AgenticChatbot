import os
import streamlit as st
from langchain_groq import ChatGroq

class GroqLLM:
    def __init__(self,userInput):
        self.user_input = userInput

    def get_llm_model(self):
        try:
            groqApiKey = self.user_input.get("GROQ_API_KEY", "")
            groqModel = self.user_input.get("selected_groq_model", "mixtral-8x7b-32768")
            
            if groqApiKey == '' and (os.getenv("GROQ_API_KEY") is None or os.getenv("GROQ_API_KEY") == ''):
                st.error("Pls enter the APi Key")
                return None
            
            if groqApiKey == '':
                groqApiKey = os.getenv("GROQ_API_KEY")

            llm = ChatGroq(api_key=groqApiKey, model_name=groqModel)
            return llm

        except Exception as e:
            st.error(f"Error : {str(e)}")    
