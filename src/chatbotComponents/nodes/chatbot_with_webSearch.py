from src.chatbotComponents.state.basicChatbotState import State


class ChatbotWithWebSearchNode:
    def __init__(self,llm_model):
        self.llm=llm_model
    
    def create_chatbot(self, tools):
        """
        Returns a chatbot node function.
        """
        llm_with_tools = self.llm.bind_tools(tools)

        def chatbot_node(state: State):
            """
            Chatbot logic for processing the input state and returning a response.
            """
            return {"messages": [llm_with_tools.invoke(state["messages"])]}

        return chatbot_node
