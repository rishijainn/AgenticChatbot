from src.chatbotComponents.state.basicChatbotState import State
from langgraph.graph import StateGraph,START,END
from src.chatbotComponents.nodes.basicChatbotNode import BasicChatbotNode
from src.chatbotComponents.nodes.chatbot_with_webSearch import ChatbotWithWebSearchNode
from langgraph.prebuilt import ToolNode,tools_condition
from src.chatbotComponents.tools.searchTool import get_tools,create_tool_node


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

    def BuildChatbotWithWebSearchGraph(self):

        tool=get_tools()
        tool_node=create_tool_node(tool)
        obj_with_web_search_tool=ChatbotWithWebSearchNode(self.model)
        chatbot_node=obj_with_web_search_tool.create_chatbot(tool)



        self.graph_builder.add_node('chatbot_with_web_search',chatbot_node)
        self.graph_builder.add_node('tools',tool_node)
        self.graph_builder.add_edge(START,"chatbot_with_web_search")
        self.graph_builder.add_conditional_edges("chatbot_with_web_search",tools_condition)
        self.graph_builder.add_edge("tools",'chatbot_with_web_search')
        self.graph_builder.add_edge("chatbot_with_web_search",END)
        return self.graph_builder.compile()


    def setup(self ,usecase:str):
        """choose the functiona s per the usecase"""
        if usecase=="Basic Chatbot":
            return self.BuildGraph()
        if usecase=="Chatbot with Web":
            return self.BuildChatbotWithWebSearchGraph()    

    
        
        
