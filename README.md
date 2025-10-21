# AI-Powered HubSpot CRM Automation Agent 🤖

Automate HubSpot CRM operations using natural language queries powered by Groq's Llama 3.3 70B model and LangChain.

## 🌟 Features

- 🤖 Natural language CRM operations
- 👥 Multi-agent architecture (Orchestrator, HubSpot, Email)
- 📧 Automatic email confirmations
- ⚡ Fast inference with Groq (Llama 3.3 70B)
- 🛡️ Robust error handling and logging
- 🎯 Function calling for dynamic operations

## 📁 Project Structure
```
hubspot-ai-agent/
│
├── config/
│   └── config.json              # API endpoints & configuration
│
├── agents/
│   ├── __init__.py
│   ├── orchestrator.py          # Global Orchestrator Agent
│   ├── hubspot_agent.py         # HubSpot CRM Agent
│   └── email_agent.py           # Email Notification Agent
│
├── tools/
│   ├── __init__.py
│   ├── hubspot_tools.py         # HubSpot API functions
│   └── email_tools.py           # Email sending functions
│
├── utils/
│   ├── __init__.py
│   ├── config_loader.py         # Configuration loader
│   └── error_handler.py         # Error handling utilities
│
├── main.py                      # Entry point
├── requirements.txt             # Dependencies
├── .env                         # API keys (create this)
└── README.md                    # This file
```

## 🚀 Quick Start

### 1. Clone & Install
```bash
git clone https://github.com/asad-masood-12/ai-powered-hubspot-crm-automation-assessment-overview.git
cd hubspot-ai-agent

# Create virtual environment
python -m venv myenv

# Activate virtual environment
# Windows:
myenv\Scripts\activate
# Mac/Linux:
source myenv/bin/activate

# Install dependencies
pip install -r requirements.txt
```

### 2. Get API Keys

#### Groq API (FREE)
```bash
1. Visit: https://console.groq.com/
2. Sign up for free account
3. Go to API Keys section
4. Create new API key
5. Copy the key (starts with gsk_...)
```

#### HubSpot API
```bash
1. Login to HubSpot: https://app.hubspot.com/
2. Go to: Settings → Integrations → Private Apps
3. Click "Create a private app"
4. Name it: "AI CRM Agent"
5. Grant these scopes:
   - crm.objects.contacts.read
   - crm.objects.contacts.write
   - crm.objects.deals.read
   - crm.objects.deals.write
6. Copy the access token
```

#### SendGrid API (FREE - 100 emails/day)
```bash
1. Visit: https://sendgrid.com/
2. Sign up for free account
3. Go to: Settings → API Keys
4. Create API Key with "Full Access" or "Mail Send" permission
5. Copy the API key
6. IMPORTANT: Go to Settings → Sender Authentication
7. Verify your sender email address (the one you'll use to send emails)
```

### 3. Configure Environment Variables

Create `.env` file in root directory:
```bash
GROQ_API_KEY=gsk_your_groq_api_key_here
HUBSPOT_API_KEY=pat-na1-your_hubspot_key_here
SENDGRID_API_KEY=SG.your_sendgrid_key_here
```

**⚠️ IMPORTANT**: Replace with your actual API keys!

### 4. Configure Email Settings

Edit `config/config.json`:
```json
{
  "hubspot": {
    "api_url": "https://api.hubapi.com",
    "endpoints": {
      "contacts": "/crm/v3/objects/contacts",
      "deals": "/crm/v3/objects/deals"
    }
  },
  "email": {
    "api_url": "https://api.sendgrid.com/v3/mail/send",
    "from_email": "your-verified-email@gmail.com",
    "from_name": "AI Agent System"
  },
  "groq": {
    "model": "llama-3.3-70b-versatile",
    "temperature": 0.7
  }
}
```

**⚠️ CRITICAL**: Change `from_email` to **YOUR personal email** that you verified in SendGrid!

Example:
```json
"from_email": "john.doe@gmail.com"
```

### 5. Run the Application
```bash
python main.py
```

You should see:
```
╔════════════════════════════════════════╗
║   AI HubSpot CRM Automation Agent      ║
║   Multi-Agent Workflow System          ║
║   Powered by Groq (Llama 3.3 70B)      ║
╚════════════════════════════════════════╝

✓ System ready! Type 'help' for examples or start entering queries.
```

## 💬 Usage Examples
```bash
# Create a contact
🤖 Enter your query: Create a contact named John Doe with email john@example.com and phone 123-456-7890

# Update a contact
🤖 Enter your query: Update contact john@example.com with new phone number 987-654-3210

# Complex operation
🤖 Enter your query: Add Sarah Smith to CRM with email sarah@company.com, phone 555-1234, company Tech Solutions
```

### Available Commands
```bash
help    # Show help and examples
exit    # Exit the application
quit    # Exit the application
```

## 📧 How Email Notifications Work

### Flow:
```
1. You create a contact → Saved in HubSpot CRM (permanent storage)
                       ↓
2. Email sent to contact's email address (notification only)
                       ↓
3. Contact receives: "Your contact has been successfully created..."
```

### Important Notes:
- ✅ **Data Storage**: Contact is permanently saved in HubSpot CRM
- 📧 **Email**: Just a confirmation notification, not data storage
- 🔍 **Verify**: Login to HubSpot dashboard to see all created contacts
- 💌 **Email Recipient**: Email is sent to the contact's email (the one you mention in query)

Example:
```bash
Query: "Create contact John with email john@example.com"
Result: 
  ✅ Contact saved in HubSpot
  ✅ Email sent to john@example.com
```

## 🛠️ Tech Stack

- **LangChain 0.3.0** - Agent framework
- **Groq** - LLM inference (Llama 3.3 70B Versatile)
- **HubSpot API** - CRM operations
- **SendGrid API** - Email notifications
- **Python 3.8+** - Core language

## 📝 Supported Operations

### Contacts
- ✅ Create contact
- ✅ Update contact
- ✅ Search contact by email

**Properties:**
- `firstname` - First name
- `lastname` - Last name
- `email` - Email address (required)
- `phone` - Phone number
- `company` - Company name
- `jobtitle` - Job title

### Deals
- ✅ Create deal
- ✅ Update deal

**Properties:**
- `dealname` - Deal name (required)
- `amount` - Amount in cents (e.g., "10000" = $100)
- `dealstage` - Deal stage
- `closedate` - Close date
- `pipeline` - Pipeline name

## 🐛 Troubleshooting

### Error: "Missing required environment variable"
```bash
# Solution: Check .env file exists and has all 3 keys
GROQ_API_KEY=gsk_...
HUBSPOT_API_KEY=pat-na1-...
SENDGRID_API_KEY=SG....
```

### Error: "Failed to send email"
```bash
# Solution: Verify sender email in SendGrid
1. Login to SendGrid
2. Settings → Sender Authentication
3. Verify your email address
4. Make sure config.json uses the same verified email
```

### Error: "Failed to create contact"
```bash
# Solution 1: Check HubSpot API key permissions
# Solution 2: Verify email format is valid
# Solution 3: Check HubSpot account is active
```

### Error: "ImportError: cannot import name"
```bash
# Solution: Ensure all __init__.py files exist
# Create empty __init__.py in:
# - agents/__init__.py
# - tools/__init__.py
# - utils/__init__.py
```

### Agent not responding
```bash
# Solution 1: Check Groq API key is valid
# Solution 2: Check internet connection
# Solution 3: Verify Groq API rate limits not exceeded
```

## 🔒 Security
```bash
# Never commit .env file
echo ".env" >> .gitignore

# Keep API keys secret
# Rotate keys regularly
# Use minimal required permissions
```

## 🚦 Rate Limits

| Service | Free Tier Limit |
|---------|----------------|
| **Groq** | 30 requests/min, 14,400/day |
| **HubSpot** | 100 requests/10 seconds |
| **SendGrid** | 100 emails/day |

## 🎯 Use Cases

- 📞 Sales teams: Quick contact creation during calls
- 📧 Marketing: Contact updates via natural language
- 💼 Business dev: Deal tracking and management
- 🤝 Customer success: Contact information updates
- 📊 Data entry: Reduce manual CRM work


**Made with ❤️ using LangChain, Groq, and Python**

⭐ Star this repo if helpful!