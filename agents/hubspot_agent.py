from typing import Dict, Any, List
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.tools import StructuredTool
from tools.hubspot_tools import HubSpotTools
from utils.error_handler import logger

class HubSpotAgent:
    """Agent for managing HubSpot CRM operations"""
    
    def __init__(self, groq_api_key: str, hubspot_api_key: str, config: Dict[str, Any]):
        self.config = config
        self.hubspot_tools_instance = HubSpotTools(hubspot_api_key, config)
        
        # Initialize LLM with Groq
        self.llm = ChatGroq(
            model=config['groq']['model'],
            temperature=config['groq']['temperature'],
            groq_api_key=groq_api_key
        )
        
        # Create tools
        self.tools = self._create_tools()
        
        # Create agent using new create_agent syntax
        self.agent = self._create_agent()
    
    def _create_tools(self) -> List[StructuredTool]:
        """Create LangChain tools from HubSpot operations"""
        
        create_contact_tool = StructuredTool.from_function(
            func=self.hubspot_tools_instance.create_contact,
            name="create_contact",
            description="Create a new contact in HubSpot CRM. Use this when user wants to add a new contact. Required properties: email. Optional: firstname, lastname, phone, company, jobtitle."
        )
        
        update_contact_tool = StructuredTool.from_function(
            func=self.hubspot_tools_instance.update_contact,
            name="update_contact",
            description="Update an existing contact in HubSpot CRM. Requires contact_id and properties dictionary with fields to update."
        )
        
        search_contact_tool = StructuredTool.from_function(
            func=self.hubspot_tools_instance.search_contact,
            name="search_contact",
            description="Search for a contact in HubSpot by email address. Use this to find contact_id before updating."
        )
        
        create_deal_tool = StructuredTool.from_function(
            func=self.hubspot_tools_instance.create_deal,
            name="create_deal",
            description="Create a new deal in HubSpot CRM. Required properties: dealname. Optional: amount, dealstage, closedate, pipeline."
        )
        
        update_deal_tool = StructuredTool.from_function(
            func=self.hubspot_tools_instance.update_deal,
            name="update_deal",
            description="Update an existing deal in HubSpot CRM. Requires deal_id and properties dictionary with fields to update."
        )
        
        return [
            create_contact_tool,
            update_contact_tool,
            search_contact_tool,
            create_deal_tool,
            update_deal_tool
        ]
    
    def _create_agent(self):
        """Create the HubSpot agent using new create_agent syntax"""
        
        # System prompt for the agent
        system_prompt = """You are a HubSpot CRM specialist agent. Your job is to perform CRM operations based on user requests.
            
When creating or updating contacts:
- Always use lowercase for property names: firstname, lastname, email, phone, company, jobtitle
- Ensure email is provided for contact creation
- For updates, search for the contact first using email to get contact_id

When creating or updating deals:
- Use properties: dealname, amount, dealstage, closedate, pipeline
- Amount should be a string representing cents (e.g., "10000" for $100)

Always provide clear confirmation of what operation was performed and the results.
If an operation fails, explain the error clearly."""
        
        # Create agent with new syntax
        agent = create_agent(
            model=self.llm,
            tools=self.tools,
            system_prompt=system_prompt
        )
        
        return agent
    
    def execute(self, task: str) -> Dict[str, Any]:
        """
        Execute a HubSpot CRM task
        
        Args:
            task: Description of the task to perform
        
        Returns:
            Dict containing the result of the operation
        """
        logger.info(f"HubSpot Agent executing task: {task}")
        
        try:
            # Invoke the agent with messages
            result = self.agent.invoke({
                "messages": [{"role": "user", "content": task}]
            })
            
            # Extract the response
            messages = result.get('messages', [])
            if messages:
                last_message = messages[-1]
                output = last_message.content if hasattr(last_message, 'content') else str(last_message)
            else:
                output = str(result)
            
            return {
                "success": True,
                "output": output,
                "result": result
            }
        except Exception as e:
            logger.error(f"HubSpot Agent error: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }