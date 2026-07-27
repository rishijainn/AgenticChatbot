import streamlit as st
from src.chatbotComponents.ui.streamlitui.uiLoader import LoadStreamlitUI
# from src.chatbotComponents.LLMS.groqllm import GroqLLM
# from src.chatbotComponents.graph.graph_builder import GraphBuilder
# from src.chatbotComponents.ui.streamlitui.display_result import DisplayResultStreamlit

def load_langgraph_agenticai_app():
    """
    Loads and runs the LangGraph AgenticAI application with Streamlit UI.
    This function initializes the UI, handles user input, configures the LLM model,
    sets up the graph based on the selected use case, and displays the output while 
    implementing exception handling for robustness.

    """

    ##Load UI
    ui=LoadStreamlitUI()
    user_input=ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from the UI.")
        return
    
    user_message = st.chat_input("Enter your message:")

    