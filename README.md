# 🚀 BolAI - Cultural AI Intelligence Platform

> **AI that understands Mumbai markets, not just Hindi words**

[![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)](https://python.org)
[![Gradio](https://img.shields.io/badge/Gradio-4.0+-orange.svg)](https://gradio.app)
[![Gemini](https://img.shields.io/badge/Google-Gemini%202.0-green.svg)](https://ai.google.dev)
[![License](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Hugging Face](https://img.shields.io/badge/🤗-Hugging%20Face-yellow)](https://huggingface.co/spaces/Yakhilesh/bolai)

## 🎯 The Problem I Solve

Most AI tools give culturally-blind responses:

**Generic AI:** *"Consider venture capital funding options and create a comprehensive business plan..."*

**BolAI:** *"Mumbai में Crawford Market के wholesale suppliers से partnership करें। Local angel investors जो food industry समझते हैं..."*

**The Difference:** BolAI understands that a Mumbai startup needs different advice than a Silicon Valley company.

---

## ✨ What Makes BolAI Special

### 🌍 True Cultural Intelligence
- **Not just translation** - Understands local business context
- **Regional awareness** - Mentions specific markets, funding networks, business practices
- **Cultural sensitivity** - Uses appropriate terminology for each region

### 🗣️ 7+ Indian Languages Supported
- **Hindi** - Mumbai, Delhi business context
- **Marathi** - Maharashtra, Pune business culture  
- **Tamil** - Chennai, Coimbatore business practices
- **Bengali** - Kolkata business environment
- **Gujarati** - Ahmedabad, Surat trading community
- **Punjabi** - Chandigarh, Ludhiana business culture
- **Bhojpuri** - Bihar, UP regional context

### 🔧 Production-Ready Features
- **Real API Integration** - Google Gemini 2.0 + Lingo Cultural API
- **Interactive Web Interface** - Clean, responsive Gradio UI
- **Error Handling** - Graceful API failures and user feedback
- **Scalable Architecture** - Easy to add more languages and regions

---

## 🚀 Quick Start Guide

### 🌍 Try Live Demo
**Hugging Face Spaces:** [https://huggingface.co/spaces/Yakhilesh/bolai](https://huggingface.co/spaces/Yakhilesh/bolai)

### 💻 Local Installation

#### Prerequisites
- Python 3.8 or higher
- Google Gemini API key
- Lingo API key (optional, has fallback)

#### 1. Installation
```bash
# Clone the repository
git clone https://github.com/YadavAkhileshh/BolAI
cd BolAI

# Install dependencies
pip install -r requirements.txt
```

#### 2. Configuration
Create a `.env` file in the project root:
```env
GEMINI_API_KEY=your_gemini_api_key_here
LINGO_API_KEY=your_lingo_api_key_here
```

**Get Your API Keys:**
- **Gemini API:** https://aistudio.google.com/app/apikey
- **Lingo API:** https://lingo.dev/en/app/projects/ur_proj/settings

#### 3. Run the Application
```bash
python app.py
```

Visit: http://localhost:7860



## 💡 Usage Examples

### Custom Input Mode
Ask any business question and compare responses:

**Input:** *"How to get funding for my restaurant?"*

**English Response:**
> "Consider traditional bank loans, SBA funding, or angel investors. Create a solid business plan with financial projections and market analysis..."

**Hindi Response:**
> "Mumbai में restaurant के लिए funding के कई options हैं। Crawford Market के wholesale suppliers से partnership करें, या फिर local angel investors जो food industry समझते हैं उनसे मिलें। Karol Bagh के business networks भी explore करें..."

### Pre-built Scenarios
Choose from curated business scenarios:
- **🚀 Startup Pitch** - Compare Silicon Valley vs local market advice
- **🏠 Property Listing** - Generic features vs local connectivity details
- **📱 App Review** - Standard review vs cultural food preferences
- **🍕 Food Order** - Basic order vs regional taste preferences
- **📚 Course Welcome** - Generic welcome vs culturally relevant examples

### Multi-Language Comparison
Select any 3 languages and see how regional business culture differs:
- **Hindi:** Mentions Mumbai markets, Delhi business hubs
- **Tamil:** References Chennai IT corridor, Coimbatore textiles
- **Marathi:** Discusses Pune startups, Mumbai financial district

---

## 🏗️ Technical Architecture

```
┌─────────────────┐    ┌──────────────────┐    ┌─────────────────┐
│   Gradio UI     │    │   Python Flask   │    │  Google Gemini  │
│   (Frontend)    │◄──►│   (Backend)      │◄──►│   2.0 Flash     │
└─────────────────┘    └──────────────────┘    └─────────────────┘
                                │
                                ▼
                       ┌──────────────────┐    ┌─────────────────┐
                       │  Cultural Data   │    │   Lingo API     │
                       │  (JSON Prompts)  │◄──►│  (Optional)     │
                       └──────────────────┘    └─────────────────┘
```

### Core Components:
- **Frontend:** Gradio web interface with dark theme
- **AI Engine:** Google Gemini 2.0 Flash for natural language processing
- **Cultural Layer:** JSON-based prompt system with regional context
- **API Integration:** Lingo API for enhanced cultural translations
- **Data Storage:** Local JSON files for prompts and configurations

---

## 📁 Project Structure

```
bolai/
├── 📄 app.py                    # Main application entry point
├── 📁 prompts/                  # Cultural translation files
│   ├── en.json                 # English prompts (baseline)
│   ├── hi.json                 # Hindi with Mumbai/Delhi context
│   ├── mr.json                 # Marathi with Maharashtra context
│   ├── ta.json                 # Tamil with Tamil Nadu context
│   ├── bn.json                 # Bengali with Bengal context
│   ├── gu.json                 # Gujarati with Gujarat context
│   ├── pa.json                 # Punjabi with Punjab context
│   └── bho.json                # Bhojpuri with Bihar/UP context
├── 🔧 lingo.config.js          # Lingo API configuration
├── 📋 requirements.txt         # Python dependencies
├── 🔐 .env                     # API keys 
├── 📖 README.md               # This file
└── 📄 LICENSE                 # MIT License
```

---

## 🌟 Key Features Deep Dive

### 1. Cultural Context Understanding
BolAI doesn't just translate words - it understands business culture:

**Example - Startup Funding:**
- **English:** Generic VC advice, Silicon Valley terminology
- **Hindi:** Mumbai angel investors, Crawford Market partnerships
- **Tamil:** Chennai IT corridor connections, local business networks
- **Marathi:** Pune startup ecosystem, Maharashtra government schemes

### 2. Interactive Demo Modes

#### Custom Input
- Enter any business question
- Choose comparison language
- Get side-by-side cultural responses

#### Pre-built Scenarios
- Curated business situations
- Demonstrates clear cultural differences
- Shows practical applications

#### Multi-Language Lab
- Compare 3 languages simultaneously
- Understand regional business variations
- Perfect for market research

### 3. Production-Ready Implementation
- **Error Handling:** Graceful API failures with user-friendly messages
- **Rate Limiting:** Handles API quotas and timeouts
- **Clean Responses:** Removes markdown formatting for readability
- **Scalable Design:** Easy to add new languages and scenarios

---

## 🔍 Example Outputs

### Startup Pitch Comparison

**English (Generic):**
> "Our fintech platform revolutionizes small business banking with AI-powered insights, competitive rates, and streamlined loan processes. We target the underserved SME market with innovative digital solutions."

**Hindi (Cultural):**
> "हमारा fintech platform छोटे दुकानदारों के लिए बनाया गया है। Mumbai के Crawford Market से लेकर Delhi के Karol Bagh तक, cash flow management सबसे बड़ी समस्या है। हमारे AI-powered insights local business patterns समझते हैं और regional banks के साथ partnership करके quick loans provide करते हैं।"

**Marathi (Regional):**
> "आमचा fintech platform महाराष्ट्रातील छोटे व्यापाऱ्यांसाठी आहे। Pune च्या FC Road वरून ते Mumbai च्या Dadar market पर्यंत, आम्ही local business culture समजतो। Maharashtra government च्या MSME schemes सोबत integrate करून आम्ही quick funding solutions देतो।"

### Key Differences:
- **Specific Markets:** Crawford Market, Karol Bagh, FC Road
- **Regional Context:** Local business patterns, government schemes
- **Cultural Terms:** Appropriate business terminology for each region

---

## 🛠️ Development & Contribution

### Adding New Languages
1. Create new JSON file in `prompts/` directory
2. Add cultural context and local business references
3. Update language choices in `app.py`
4. Test with real business scenarios

### Improving Cultural Context
1. Research local business practices
2. Add specific market references
3. Include regional terminology
4. Validate with native speakers

### Technical Improvements
- Add caching for API responses
- Implement user authentication
- Add analytics and usage tracking
- Create mobile-responsive design

---

## 🔮 Future Enhancements

### Next Steps
- [ ] Add more regional dialects and languages
- [ ] Industry-specific contexts (healthcare, education, agriculture)
- [ ] Voice input/output capabilities
- [ ] Mobile application
- [ ] Integration with local business databases
- [ ] API for third-party integration
- [ ] Analytics dashboard for usage insights

---

## 🤝 Contributing

I welcome contributions! Here's how you can help:

1. **Fork the repository**
2. **Create a feature branch:** `git checkout -b feature/new-language`
3. **Add your improvements:** New languages, cultural contexts, or features
4. **Test thoroughly:** Ensure cultural accuracy and technical functionality
5. **Submit a pull request:** With detailed description of changes

### Contribution Guidelines:
- **Cultural Accuracy:** Validate with native speakers
- **Code Quality:** Follow Python PEP 8 standards
- **Documentation:** Update README and comments
- **Testing:** Include test cases for new features

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- **Google AI** for Gemini 2.0 Flash API
- **Lingo** for cultural translation services
- **Gradio** for the amazing web interface framework
- **Indian Business Community** for cultural insights and validation


## 🎯 Project Vision

**Built for the Indian startup ecosystem where local context matters in business decisions.**

---
