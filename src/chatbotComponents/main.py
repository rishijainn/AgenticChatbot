import streamlit as st
from src.chatbotComponents.ui.streamlitui.uiLoader import LoadStreamlitUI
from src.chatbotComponents.LLMS.groqmodel import GroqLLM
from src.chatbotComponents.graph.graph_builder import graphBuilder
from src.chatbotComponents.ui.streamlitui.display_result import DisplayResultStreamlit

def load_langgraph_agenticai_app():
    """
    Loads and runs the LangGraph AgenticAI application with Streamlit UI.
    This function initializes the UI, handles user input, configures the LLM model,
    sets up the graph based on the selected use case, and displays the output while 
    implementing exception handling for robustness.

    """


    ui=LoadStreamlitUI()
    user_input=ui.load_streamlit_ui()

    if not user_input:
        st.error("Error: Failed to load user input from the UI.")
        return
    
    if st.session_state.IsFetchButtonClicked:
        user_message = st.session_state.timeframe
    else:
        user_message = st.chat_input("Enter your message:")

    if user_message:
        try:
            llm_config=GroqLLM(userInput=user_input)
            llm_model=llm_config.get_llm_model()

            if not llm_model:
                st.error("Failed to load LLM model. Please check your configuration and try again.")
                return

            useCase=user_input.get("selected_usecase")    

            graph=graphBuilder(model=llm_model)
            try:
                compiled_graph = graph.setup(usecase=useCase)
                if compiled_graph is None:
                    st.error("Usecase not supported or graph failed to build.")
                    return
                
                display=DisplayResultStreamlit(usecase=useCase, graph=compiled_graph, user_message=user_message)
                display.display_result_on_ui()

            except Exception as e:
                st.error(f"Error during graph execution: {str(e)}")
    
        except Exception as e:
            st.error(f"Error initializing components: {str(e)}")

    