import requests
from typing import Dict, Any, Optional
from utils.error_handler import handle_errors, log_function_call, HubSpotException, logger

class HubSpotTools:
    """Tools for HubSpot CRM operations"""
    
    def __init__(self, api_key: str, config: Dict[str, Any]):
        self.api_key = api_key
        self.base_url = config['hubspot']['api_url']
        self.endpoints = config['hubspot']['endpoints']
        self.headers = {
            'Authorization': f'Bearer {api_key}',
            'Content-Type': 'application/json'
        }
    
    @handle_errors
    @log_function_call
    def create_contact(self, properties: Dict[str, str]) -> Dict[str, Any]:
        """
        Create a new contact in HubSpot
        
        Args:
            properties: Contact properties (firstname, lastname, email, phone, etc.)
        
        Returns:
            Dict containing success status and contact details
        """
        url = f"{self.base_url}{self.endpoints['contacts']}"
        
        payload = {
            "properties": properties
        }
        
        logger.info(f"Creating contact with properties: {properties}")
        
        response = requests.post(url, json=payload, headers=self.headers)
        
        if response.status_code == 201:
            data = response.json()
            return {
                "success": True,
                "contact_id": data.get('id'),
                "properties": data.get('properties'),
                "message": "Contact created successfully"
            }
        else:
            error_msg = response.json().get('message', 'Unknown error')
            raise HubSpotException(f"Failed to create contact: {error_msg}")
    
    @handle_errors
    @log_function_call
    def update_contact(self, contact_id: str, properties: Dict[str, str]) -> Dict[str, Any]:
        """
        Update an existing contact in HubSpot
        
        Args:
            contact_id: HubSpot contact ID
            properties: Contact properties to update
        
        Returns:
            Dict containing success status and updated contact details
        """
        url = f"{self.base_url}{self.endpoints['contacts']}/{contact_id}"
        
        payload = {
            "properties": properties
        }
        
        logger.info(f"Updating contact {contact_id} with properties: {properties}")
        
        response = requests.patch(url, json=payload, headers=self.headers)
        
        if response.status_code == 200:
            data = response.json()
            return {
                "success": True,
                "contact_id": data.get('id'),
                "properties": data.get('properties'),
                "message": "Contact updated successfully"
            }
        else:
            error_msg = response.json().get('message', 'Unknown error')
            raise HubSpotException(f"Failed to update contact: {error_msg}")
    
    @handle_errors
    @log_function_call
    def search_contact(self, email: str) -> Dict[str, Any]:
        """
        Search for a contact by email
        
        Args:
            email: Contact email address
        
        Returns:
            Dict containing contact details if found
        """
        url = f"{self.base_url}/crm/v3/objects/contacts/search"
        
        payload = {
            "filterGroups": [
                {
                    "filters": [
                        {
                            "propertyName": "email",
                            "operator": "EQ",
                            "value": email
                        }
                    ]
                }
            ]
        }
        
        logger.info(f"Searching for contact with email: {email}")
        
        response = requests.post(url, json=payload, headers=self.headers)
        
        if response.status_code == 200:
            data = response.json()
            results = data.get('results', [])
            
            if results:
                contact = results[0]
                return {
                    "success": True,
                    "found": True,
                    "contact_id": contact.get('id'),
                    "properties": contact.get('properties')
                }
            else:
                return {
                    "success": True,
                    "found": False,
                    "message": "Contact not found"
                }
        else:
            error_msg = response.json().get('message', 'Unknown error')
            raise HubSpotException(f"Failed to search contact: {error_msg}")
    
    @handle_errors
    @log_function_call
    def create_deal(self, properties: Dict[str, str]) -> Dict[str, Any]:
        """
        Create a new deal in HubSpot
        
        Args:
            properties: Deal properties (dealname, amount, dealstage, etc.)
        
        Returns:
            Dict containing success status and deal details
        """
        url = f"{self.base_url}{self.endpoints['deals']}"
        
        payload = {
            "properties": properties
        }
        
        logger.info(f"Creating deal with properties: {properties}")
        
        response = requests.post(url, json=payload, headers=self.headers)
        
        if response.status_code == 201:
            data = response.json()
            return {
                "success": True,
                "deal_id": data.get('id'),
                "properties": data.get('properties'),
                "message": "Deal created successfully"
            }
        else:
            error_msg = response.json().get('message', 'Unknown error')
            raise HubSpotException(f"Failed to create deal: {error_msg}")
    
    @handle_errors
    @log_function_call
    def update_deal(self, deal_id: str, properties: Dict[str, str]) -> Dict[str, Any]:
        """
        Update an existing deal in HubSpot
        
        Args:
            deal_id: HubSpot deal ID
            properties: Deal properties to update
        
        Returns:
            Dict containing success status and updated deal details
        """
        url = f"{self.base_url}{self.endpoints['deals']}/{deal_id}"
        
        payload = {
            "properties": properties
        }
        
        logger.info(f"Updating deal {deal_id} with properties: {properties}")
        
        response = requests.patch(url, json=payload, headers=self.headers)
        
        if response.status_code == 200:
            data = response.json()
            return {
                "success": True,
                "deal_id": data.get('id'),
                "properties": data.get('properties'),
                "message": "Deal updated successfully"
            }
        else:
            error_msg = response.json().get('message', 'Unknown error')
            raise HubSpotException(f"Failed to update deal: {error_msg}")