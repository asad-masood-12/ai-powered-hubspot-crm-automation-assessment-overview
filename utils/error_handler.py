import logging
from functools import wraps
from typing import Callable, Any

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)

logger = logging.getLogger(__name__)

class AgentException(Exception):
    """Base exception for agent errors"""
    pass

class HubSpotException(AgentException):
    """Exception for HubSpot API errors"""
    pass

class EmailException(AgentException):
    """Exception for Email API errors"""
    pass

class ConfigException(AgentException):
    """Exception for configuration errors"""
    pass

def handle_errors(func: Callable) -> Callable:
    """Decorator to handle errors gracefully"""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        try:
            return func(*args, **kwargs)
        except HubSpotException as e:
            logger.error(f"HubSpot Error in {func.__name__}: {str(e)}")
            return {"success": False, "error": f"HubSpot operation failed: {str(e)}"}
        except EmailException as e:
            logger.error(f"Email Error in {func.__name__}: {str(e)}")
            return {"success": False, "error": f"Email operation failed: {str(e)}"}
        except ConfigException as e:
            logger.error(f"Config Error in {func.__name__}: {str(e)}")
            return {"success": False, "error": f"Configuration error: {str(e)}"}
        except Exception as e:
            logger.error(f"Unexpected Error in {func.__name__}: {str(e)}")
            return {"success": False, "error": f"Unexpected error: {str(e)}"}
    return wrapper

def log_function_call(func: Callable) -> Callable:
    """Decorator to log function calls"""
    @wraps(func)
    def wrapper(*args, **kwargs) -> Any:
        logger.info(f"Calling function: {func.__name__}")
        result = func(*args, **kwargs)
        logger.info(f"Function {func.__name__} completed")
        return result
    return wrapper