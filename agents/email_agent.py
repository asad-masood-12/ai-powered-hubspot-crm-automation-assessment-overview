from typing import Dict, Any, List
from langchain.agents import create_agent
from langchain_groq import ChatGroq
from langchain_core.tools import StructuredTool
from tools.email_tools import EmailTools
from utils.error_handler import logger

class EmailAgent:
    """Agent for sending email notifications"""
    
    def __init__(self, groq_api_key: str, sendgrid_api_key: str, config: Dict[str, Any]):
        self.config = config
        self.email_tools_instance = EmailTools(sendgrid_api_key, config)
        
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
        """Create LangChain tools from Email operations"""
        
        send_email_tool = StructuredTool.from_function(
            func=self.email_tools_instance.send_email,
            name="send_email",
            description="Send an email notification. Requires: to_email, subject, content. Optional: to_name."
        )
        
        return [send_email_tool]
    
    def _create_agent(self):
        """Create the Email agent using new create_agent syntax"""
        
        # System prompt for the agent
        system_prompt = """You are an email notification specialist agent. Your job is to send confirmation emails based on operations performed.
            
When sending emails:
- Create clear, professional subject lines
- Format the content in a user-friendly HTML format
- Include all relevant details about the operation
- Be concise but informative

Always confirm when the email has been sent successfully."""
        
        # Create agent with new syntax
        agent = create_agent(
            model=self.llm,
            tools=self.tools,
            system_prompt=system_prompt
        )
        
        return agent
    
    def execute(self, task: str) -> Dict[str, Any]:
        """
        Execute an email task
        
        Args:
            task: Description of the email to send
        
        Returns:
            Dict containing the result of the operation
        """
        logger.info(f"Email Agent executing task: {task}")
        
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
            logger.error(f"Email Agent error: {str(e)}")
            return {
                "success": False,
                "error": str(e)
            }
    
    def send_confirmation(
        self, 
        to_email: str, 
        operation: str, 
        entity_type: str, 
        details: Dict[str, Any],
        to_name: str = None
    ) -> Dict[str, Any]:
        """
        Send a confirmation email for a completed operation
        
        Args:
            to_email: Recipient email
            operation: Operation performed (create, update)
            entity_type: Type of entity (contact, deal)
            details: Details of the operation
            to_name: Recipient name
        
        Returns:
            Dict containing success status
        """
        subject = f"HubSpot CRM: {operation.capitalize()} {entity_type.capitalize()} Confirmation"
        content = self.email_tools_instance.format_confirmation_email(operation, entity_type, details)
        
        return self.email_tools_instance.send_email(to_email, subject, content, to_name)