from src.chatbotComponents.state.basicChatbotState import State
from langgraph.graph import StateGraph,START,END
from src.chatbotComponents.nodes.basicChatbotNode import BasicChatbotNode
from src.chatbotComponents.nodes.chatbot_with_webSearch import ChatbotWithWebSearchNode
from langgraph.prebuilt import ToolNode,tools_condition
from src.chatbotComponents.tools.searchTool import get_tools,create_tool_node
from src.chatbotComponents.nodes.ai_news_node import AINewsNode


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

    def ai_news_builder_graph(self):

        ai_news_node=AINewsNode(self.model)

        ## added the nodes

        self.graph_builder.add_node("fetch_news",ai_news_node.fetch_news)
        self.graph_builder.add_node("summarize_news",ai_news_node.summarize_news)
        self.graph_builder.add_node("save_result",ai_news_node.save_result)

        #added the edges

        self.graph_builder.set_entry_point("fetch_news")
        self.graph_builder.add_edge("fetch_news","summarize_news")
        self.graph_builder.add_edge("summarize_news","save_result")
        self.graph_builder.add_edge("save_result", END)
        return self.graph_builder.compile()



    def setup(self ,usecase:str):
        """choose the functiona s per the usecase"""
        if usecase=="Basic Chatbot":
            return self.BuildGraph()
        if usecase=="Chatbot with Web":
            return self.BuildChatbotWithWebSearchGraph()
        if usecase=="AI News Bot":
            return self.ai_news_builder_graph()         

    
        
        
