# 📄 Resume Tailor Agent


<div align="center">

![Python Version](https://img.shields.io/badge/python-3.8%2B-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![LangChain](https://img.shields.io/badge/LangChain-1.1.3-orange.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.52.1-red.svg)

**AI-powered resume customization tool that tailors your resume for each job application**

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Documentation](#-documentation) • [Contributing](#-contributing)

</div>

---

## 🎯 Overview

Resume Tailor Agent is an intelligent application that uses Large Language Models (LLMs) to automatically customize your resume for specific job descriptions. It analyzes job requirements, identifies key skills and keywords, and generates a tailored resume, cover letter, and skill gap analysis.

##### Streamlit Link:- https://resume-tailor-agenttabreadme-ov-file-6ua8g6eotvwcmrpbyy6tpy.streamlit.app (Please Consider Star ⭐️ If you find it helpful)


### Why Resume Tailor Agent?

- **🎯 ATS Optimization**: Automatically incorporates relevant keywords for Applicant Tracking Systems
- **⚡ Time-Saving**: Generates tailored resumes in minutes instead of hours
- **📊 Skill Gap Analysis**: Identifies missing skills and provides actionable recommendations
- **✉️ Cover Letter Generation**: Creates personalized cover letters aligned with job requirements
- **🔄 Multiple Outputs**: Generates professional PDFs for resume, cover letter, and analysis
- **🆓 Free Options**: Supports both Groq (free tier) and OpenAI APIs

---

## ✨ Features

### Core Capabilities

- **Resume Tailoring**: Automatically restructures and rewords your resume to highlight relevant experience
- **Cover Letter Generation**: Creates compelling, personalized cover letters
- **Skill Gap Analysis**: Provides detailed analysis with match scores and recommendations
- **PDF Input/Output**: Parses PDF resumes and generates professional PDF outputs
- **Dual LLM Support**: Choose between Groq (free) or OpenAI APIs
- **Two Interfaces**:
  - 🖥️ **CLI**: Fast command-line interface for power users
  - 🌐 **Web UI**: Beautiful Streamlit interface for easy interaction

### Technology Stack

- **LangChain**: Advanced prompt engineering and LLM orchestration
- **Groq/OpenAI**: State-of-the-art language models
- **Streamlit**: Interactive web interface
- **ReportLab**: Professional PDF generation
- **pdfplumber**: Intelligent PDF parsing
- **Rich**: Beautiful CLI output

---

## 🚀 Quick Start

### Prerequisites

- Python 3.8 or higher (Python 3.13 supported!)
- pip package manager
- Groq or OpenAI API key

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/yourusername/resume-tailor-agent.git
   cd resume-tailor-agent
   ```

2. **Create virtual environment**
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure API keys**
   ```bash
   cp .env.example .env
   nano .env  # Edit with your favorite editor
   ```

   Add your API key:
   ```env
   LLM_PROVIDER=groq  # or openai
   GROQ_API_KEY=your_groq_api_key_here
   MODEL_NAME=mixtral-8x7b-32768
   ```

---

## 📖 Usage

### Web Interface (Recommended for Beginners)

Launch the Streamlit web app:

```bash
streamlit run app.py
```

Then open your browser to `http://localhost:8501`

**Features:**
- 📤 Drag-and-drop file upload
- ⚙️ Live configuration editing
- 📊 Interactive results viewing
- ⬇️ One-click PDF downloads

### Command-Line Interface

**Generate full application package:**
```bash
python cli.py tailor -r resume.pdf -j job_description.pdf -o output/
```

**Analyze skill gaps only:**
```bash
python cli.py analyze -r resume.pdf -j job_description.pdf
```

**Check configuration:**
```bash
python cli.py config
```

**Override LLM provider:**
```bash
python cli.py tailor -r resume.pdf -j job.pdf --provider groq
```

---

## 🎨 Demo

### CLI Demo
```bash
$ python cli.py tailor -r resume.pdf -j job.pdf

╭─────────────────────────────────╮
│ Resume Tailor Agent             │
│ Provider: groq                  │
│ Model: mixtral-8x7b-32768       │
╰─────────────────────────────────╯

⠹ Generating tailored resume...
⠹ Generating cover letter...
⠹ Analyzing skill gaps...
⠹ Generating PDF files...
✓ Complete!

Success! Generated files:
  • Resume: output/application_resume.pdf
  • Cover Letter: output/application_cover_letter.pdf
  • Analysis: output/application_analysis.pdf
```

### Web UI Screenshots

> 📸 Add screenshots here after first run

---

## 🗂️ Project Structure

```
resume-tailor-agent/
├── agent.py              # LangChain agent with prompt templates
├── pdf_parser.py         # PDF parsing utilities
├── pdf_generator.py      # PDF generation for outputs
├── config.py             # Configuration management
├── cli.py                # Command-line interface
├── app.py                # Streamlit web interface
├── requirements.txt      # Python dependencies
├── .env.example          # Environment variables template
├── .gitignore           # Git ignore patterns
├── LICENSE              # MIT License
├── README.md            # This file
├── CONTRIBUTING.md      # Contribution guidelines
└── CHANGELOG.md         # Version history
```

---

## 🔧 Configuration

### API Keys

#### Get a Groq API Key (Free)
1. Visit [console.groq.com](https://console.groq.com/)
2. Sign up for a free account
3. Navigate to API Keys section
4. Create a new API key
5. Copy and paste into `.env`

#### Get an OpenAI API Key
1. Visit [platform.openai.com](https://platform.openai.com/)
2. Sign up and add payment method
3. Navigate to API Keys
4. Create a new API key
5. Copy and paste into `.env`

### Supported Models

**Groq (Recommended - Free Tier Available):**
- `mixtral-8x7b-32768` (default, excellent quality)
- `llama-3.1-70b-versatile` (high quality)
- `llama-3.1-8b-instant` (fastest)

**OpenAI:**
- `gpt-4-turbo-preview` (best quality, expensive)
- `gpt-4o` (balanced)
- `gpt-3.5-turbo` (fast and cheap)

---

## 📚 Documentation

### How It Works

1. **PDF Parsing**: Extracts text from your resume and job description PDFs
2. **LLM Processing**: Uses advanced prompts to analyze and tailor content
3. **Content Generation**: Creates three outputs:
   - Tailored Resume with optimized keywords
   - Personalized Cover Letter
   - Skill Gap Analysis with recommendations
4. **PDF Generation**: Formats and exports professional PDFs

### Customization

#### Modify Prompts

Edit prompt templates in `agent.py`:

```python
self.resume_template = PromptTemplate(
    input_variables=["resume", "job_description"],
    template="""Your custom prompt here..."""
)
```

#### Adjust PDF Styling

Edit styling in `pdf_generator.py`:

```python
def _setup_custom_styles(self):
    # Modify fonts, colors, spacing
    self.styles.add(ParagraphStyle(
        name='CustomTitle',
        fontSize=18,
        textColor='#2C3E50',
        # ... more customization
    ))
```

---

## 🤝 Contributing

Contributions are welcome! Please check out our [Contributing Guidelines](CONTRIBUTING.md).

### Quick Contribution Guide

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

---

## 🐛 Troubleshooting

### Common Issues

**"No text content found in PDF"**
- Ensure your PDF is text-based, not a scanned image
- Try re-saving your PDF or converting it to a different format

**"API key not configured"**
- Check `.env` file exists and has the correct API key
- Verify the key format matches your provider (Groq keys start with `gsk_`)

**Import errors**
- Reinstall dependencies: `pip install -r requirements.txt --upgrade`
- Ensure you're using Python 3.8 or higher

**PDF generation fails**
- Check write permissions in the output directory
- Ensure sufficient disk space

---

## 📝 Tips for Best Results

1. **Use Clear PDFs**: Text-based PDFs work best, avoid scanned images
2. **Detailed Job Descriptions**: More detailed JDs lead to better tailoring
3. **Choose the Right Model**:
   - Groq Mixtral: Fast, free, great quality
   - GPT-4: Best quality, costs money
   - GPT-3.5: Fast and cheap, good for testing
4. **Review and Edit**: Always review AI-generated content before submission
5. **Maintain Truthfulness**: The agent enhances existing content, don't claim false experience

---

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgments

- Built with [LangChain](https://langchain.com/) for LLM orchestration
- Powered by [Groq](https://groq.com/) and [OpenAI](https://openai.com/) APIs
- PDF handling with [pdfplumber](https://github.com/jsvine/pdfplumber) and [ReportLab](https://www.reportlab.com/)
- Web UI built with [Streamlit](https://streamlit.io/)
- CLI powered by [Rich](https://github.com/Textualize/rich) and [Click](https://click.palletsprojects.com/)

---

## 🌟 Star History

If you find this project helpful, please consider giving it a star! ⭐

---

## 📬 Contact

- **Issues**: [GitHub Issues](https://github.com/yourusername/resume-tailor-agent/issues)
- **Discussions**: [GitHub Discussions](https://github.com/yourusername/resume-tailor-agent/discussions)

---

<div align="center">

Made with ❤️ by developers, for job seekers

**[⬆ back to top](#-resume-tailor-agent)**

</div>
