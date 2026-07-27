
from src.chatbotComponents.state.basicChatbotState import State

class BasicChatbotNode:
    def __init__(self,llm_model):
        self.llm=llm_model
    
    def process(self,state:State)->dict:
        """
        process the input and give valid output
        """
        return {"messages":self.llm.invoke(state["messages"])}