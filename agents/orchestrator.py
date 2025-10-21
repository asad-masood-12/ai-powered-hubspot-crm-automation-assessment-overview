from typing import Dict, Any
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.tools import StructuredTool
from agents.hubspot_agent import HubSpotAgent
from agents.email_agent import EmailAgent
from utils.error_handler import logger

class OrchestratorAgent:
    """Global Orchestrator Agent that delegates tasks to specialized agents"""
    
    def __init__(
        self, 
        groq_api_key: str, 
        hubspot_api_key: str, 
        sendgrid_api_key: str,
        config: Dict[str, Any]
    ):
        self.config = config
        
        # Initialize specialized agents
        self.hubspot_agent = HubSpotAgent(groq_api_key, hubspot_api_key, config)
        self.email_agent = EmailAgent(groq_api_key, sendgrid_api_key, config)
        
        # Initialize LLM with Groq
        self.llm = ChatGroq(
            model=config['groq']['model'],
            temperature=config['groq']['temperature'],
            groq_api_key=groq_api_key
        )
        
        # Create tools
        self.tools = self._create_tools()
        
        # Create orchestrator agent using new create_agent syntax
        self.agent = self._create_agent()
    
    def _create_tools(self) -> list:
        """Create tools for delegating to specialized agents"""
        
        hubspot_tool = StructuredTool.from_function(
            func=self._delegate_to_hubspot,
            name="delegate_to_hubspot_agent",
            description="""Use this tool to perform HubSpot CRM operations. 
            This includes: creating contacts, updating contacts, searching contacts, creating deals, updating deals.
            Pass the full task description as a string."""
        )
        
        email_tool = StructuredTool.from_function(
            func=self._delegate_to_email,
            name="delegate_to_email_agent",
            description="""Use this tool to send email notifications.
            Pass instructions about what email to send including recipient, subject, and content details."""
        )
        
        return [hubspot_tool, email_tool]
    
    def _delegate_to_hubspot(self, task: str) -> str:
        """Delegate task to HubSpot Agent"""
        logger.info(f"Delegating to HubSpot Agent: {task}")
        result = self.hubspot_agent.execute(task)
        return str(result)
    
    def _delegate_to_email(self, task: str) -> str:
        """Delegate task to Email Agent"""
        logger.info(f"Delegating to Email Agent: {task}")
        result = self.email_agent.execute(task)
        return str(result)
    
    def _create_agent(self):
        """Create the orchestrator agent using new create_agent syntax"""
        
        # System prompt for the orchestrator
        system_prompt = """You are a Global Orchestrator Agent that manages workflow automation tasks.
            
Your responsibilities:
1. Analyze user queries to understand their intent
2. Determine which specialized agent(s) to delegate tasks to
3. Coordinate between HubSpot Agent and Email Agent
4. Provide clear, comprehensive responses to the user

Workflow Pattern:
1. For CRM operations (create/update contacts or deals):
   - First, delegate to the HubSpot Agent to perform the operation
   - Then, delegate to the Email Agent to send a confirmation
   
2. Extract key information from user queries:
   - Contact info: name, email, phone, company, job title
   - Deal info: deal name, amount, stage, close date
   - Operation type: create, update, search

3. Always send an email confirmation after successful CRM operations

Be intelligent about understanding user intent even if they don't use exact keywords.
For example: "Add John to CRM" means create a contact, "Change Sarah's phone number" means update a contact.

Provide clear summaries of what was accomplished."""
        
        # Create agent with new syntax
        agent = create_agent(
            model=self.llm,
            tools=self.tools,
            system_prompt=system_prompt
        )
        
        return agent
    
    def process_query(self, query: str) -> Dict[str, Any]:
        """
        Process a user query and orchestrate the workflow
        
        Args:
            query: User's natural language query
        
        Returns:
            Dict containing the result of the operation
        """
        logger.info(f"Orchestrator processing query: {query}")
        
        try:
            # Invoke the agent with messages
            result = self.agent.invoke({
                "messages": [{"role": "user", "content": query}]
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
                "query": query,
                "output": output,
                "full_result": result
            }
        except Exception as e:
            logger.error(f"Orchestrator error: {str(e)}")
            return {
                "success": False,
                "query": query,
                "error": str(e)
            }