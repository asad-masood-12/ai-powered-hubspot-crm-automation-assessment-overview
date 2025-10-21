"""
AI-Powered Autonomous Agent for HubSpot CRM Workflow Automation
Main entry point for the application
Uses Groq API with Llama 3.3 70B Versatile model
"""

import sys
from utils.config_loader import ConfigLoader
from utils.error_handler import logger
from agents.orchestrator import OrchestratorAgent

def print_banner():
    """Print application banner"""
    banner = """
    ╔════════════════════════════════════════╗
    ║   AI HubSpot CRM Automation Agent      ║
    ║   Multi-Agent Workflow System          ║
    ║   Powered by Groq (Llama 3.3 70B)      ║
    ╚════════════════════════════════════════╝
    """
    print(banner)

def print_help():
    """Print help information"""
    help_text = """
    Available Commands:
    -------------------
    - Type your query in natural language
    - Examples:
      • "Create a contact named John Doe with email john@example.com and phone 123-456-7890"
      • "Update contact john@example.com with new phone number 987-654-3210"
      • "Create a deal named 'Q4 Enterprise Deal' with amount 50000"
      • "Add Sarah Smith to CRM with email sarah@company.com, company Acme Inc"
    
    - Type 'help' to see this message
    - Type 'exit' or 'quit' to exit the application
    """
    print(help_text)

def main():
    """Main application entry point"""
    
    print_banner()
    
    try:
        # Load configuration
        logger.info("Loading configuration...")
        config_loader = ConfigLoader()
        config = config_loader.config
        
        # Get API keys
        groq_api_key = config_loader.get_api_key('groq')
        hubspot_api_key = config_loader.get_api_key('hubspot')
        sendgrid_api_key = config_loader.get_api_key('sendgrid')
        
        logger.info("Configuration loaded successfully")
        logger.info(f"Using Groq model: {config['groq']['model']}")
        
        # Initialize Orchestrator Agent
        logger.info("Initializing AI Agents...")
        orchestrator = OrchestratorAgent(
            groq_api_key=groq_api_key,
            hubspot_api_key=hubspot_api_key,
            sendgrid_api_key=sendgrid_api_key,
            config=config
        )
        logger.info("AI Agents initialized successfully")
        
        print("\n✓ System ready! Type 'help' for examples or start entering queries.\n")
        
        # Main interaction loop
        while True:
            try:
                # Get user input
                user_query = input("\n🤖 Enter your query: ").strip()
                
                # Handle commands
                if user_query.lower() in ['exit', 'quit']:
                    print("\n👋 Goodbye! Shutting down the AI Agent system...")
                    break
                
                if user_query.lower() == 'help':
                    print_help()
                    continue
                
                if not user_query:
                    print("⚠️  Please enter a valid query")
                    continue
                
                # Process the query
                print(f"\n⚙️  Processing your request...\n")
                result = orchestrator.process_query(user_query)
                
                # Display result
                print("\n" + "="*60)
                if result['success']:
                    print("✅ SUCCESS")
                    print("="*60)
                    print(f"\n{result['output']}")
                else:
                    print("❌ ERROR")
                    print("="*60)
                    print(f"\n{result['error']}")
                print("="*60)
                
            except KeyboardInterrupt:
                print("\n\n👋 Interrupted by user. Shutting down...")
                break
            except Exception as e:
                logger.error(f"Error in main loop: {str(e)}")
                print(f"\n❌ An error occurred: {str(e)}")
                print("Please try again or type 'exit' to quit.")
    
    except Exception as e:
        logger.error(f"Fatal error: {str(e)}")
        print(f"\n❌ Fatal Error: {str(e)}")
        print("Please check your configuration and try again.")
        sys.exit(1)

if __name__ == "__main__":
    main()