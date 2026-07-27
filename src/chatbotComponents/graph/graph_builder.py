from src.chatbotComponents.state.basicChatbotState import State
from langgraph.graph import StateGraph,START,END
from src.chatbotComponents.nodes.basicChatbotNode import BasicChatbotNode

class graphBuilder:
    def __init__(self,model):
        self.model=model
        self.graph_builder=StateGraph(State)
    
    def BuildGraph(self):
        self.basicChatbot=BasicChatbotNode(self.model)
        self.graph_builder.add_node("chatbot",self.basicChatbot.process)
        self.graph_builder.add_edge(START,"chatbot")
        self.graph_builder.add_edge("chatbot",END)
        return self.graph_builder.compile()

    def setup(self ,usecase:str):
        """choose the functiona s per the usecase"""
        if usecase=="Basic Chatbot":
            return self.BuildGraph()