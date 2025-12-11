"""Streamlit web interface for Resume Tailor Agent."""
import streamlit as st
import os
import tempfile
from agent import ResumeTailorAgent
from pdf_parser import ResumeParser
from pdf_generator import PDFGenerator
from config import settings

# Page configuration
st.set_page_config(
    page_title="Resume Tailor Agent",
    page_icon="📄",
    layout="wide"
)

# Custom CSS
st.markdown("""
    <style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        color: #2C3E50;
        text-align: center;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.2rem;
        color: #7F8C8D;
        text-align: center;
        margin-bottom: 2rem;
    }
    .stAlert {
        margin-top: 1rem;
    }
    </style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">📄 Resume Tailor Agent</div>', unsafe_allow_html=True)
st.markdown('<div class="sub-header">AI-powered resume customization for every job application</div>', unsafe_allow_html=True)

# Sidebar for configuration
with st.sidebar:
    st.header("⚙️ Configuration")

    provider = st.selectbox(
        "LLM Provider",
        ["groq", "openai"],
        index=0 if settings.llm_provider == "groq" else 1
    )

    # Update provider
    settings.llm_provider = provider

    # API Key input
    if provider == "openai":
        api_key = st.text_input("OpenAI API Key", value=settings.openai_api_key, type="password")
        settings.openai_api_key = api_key
        default_model = "gpt-4-turbo-preview"
    else:
        api_key = st.text_input("Groq API Key", value=settings.groq_api_key, type="password")
        settings.groq_api_key = api_key
        default_model = "mixtral-8x7b-32768"

    model_name = st.text_input("Model Name (optional)", value=settings.model_name or default_model)
    settings.model_name = model_name

    # Show status
    if settings.validate_api_keys():
        st.success("✅ API Key configured")
    else:
        st.error("❌ Please enter your API key")

    st.divider()

    st.markdown("""
    ### 📚 How to Use
    1. Upload your resume (PDF)
    2. Upload job description (PDF)
    3. Click "Tailor My Resume"
    4. Download generated files
    """)

# Main interface
col1, col2 = st.columns(2)

with col1:
    st.subheader("📄 Your Resume")
    resume_file = st.file_uploader("Upload your resume (PDF)", type=['pdf'], key="resume")

    if resume_file:
        st.success(f"Uploaded: {resume_file.name}")

with col2:
    st.subheader("📋 Job Description")
    jd_file = st.file_uploader("Upload job description (PDF)", type=['pdf'], key="jd")

    if jd_file:
        st.success(f"Uploaded: {jd_file.name}")

st.divider()

# Action buttons
col_btn1, col_btn2, col_btn3 = st.columns([1, 1, 2])

with col_btn1:
    analyze_only = st.button("🔍 Analyze Skill Gaps Only", use_container_width=True)

with col_btn2:
    tailor_button = st.button("✨ Tailor My Resume", type="primary", use_container_width=True)

# Process files
if (tailor_button or analyze_only) and resume_file and jd_file:
    if not settings.validate_api_keys():
        st.error("❌ Please configure your API key in the sidebar")
    else:
        try:
            with st.spinner("Processing your files..."):
                # Save uploaded files temporarily
                with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_resume:
                    tmp_resume.write(resume_file.read())
                    resume_path = tmp_resume.name

                with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp_jd:
                    tmp_jd.write(jd_file.read())
                    jd_path = tmp_jd.name

                # Parse documents
                with st.status("Parsing documents...", expanded=True) as status:
                    st.write("📄 Reading resume...")
                    resume_text = ResumeParser.extract_text_from_pdf(resume_path)

                    st.write("📋 Reading job description...")
                    jd_text = ResumeParser.extract_text_from_pdf(jd_path)

                    st.write("🤖 Initializing AI agent...")
                    agent = ResumeTailorAgent()

                    if analyze_only:
                        st.write("🔍 Analyzing skill gaps...")
                        skill_gap_analysis = agent.analyze_skill_gaps(resume_text, jd_text)
                        status.update(label="✅ Analysis complete!", state="complete")

                        # Display analysis
                        st.subheader("📊 Skill Gap Analysis")
                        st.markdown(skill_gap_analysis)

                    else:
                        st.write("✍️ Tailoring resume...")
                        tailored_resume = agent.tailor_resume(resume_text, jd_text)

                        st.write("✉️ Generating cover letter...")
                        cover_letter = agent.generate_cover_letter(resume_text, jd_text)

                        st.write("🔍 Analyzing skill gaps...")
                        skill_gap_analysis = agent.analyze_skill_gaps(resume_text, jd_text)

                        st.write("📄 Creating PDF files...")
                        pdf_gen = PDFGenerator()
                        output_dir = tempfile.mkdtemp()
                        output_files = pdf_gen.generate_complete_package(
                            tailored_resume,
                            cover_letter,
                            skill_gap_analysis,
                            output_dir
                        )

                        status.update(label="✅ Complete!", state="complete")

                        # Display results in tabs
                        tab1, tab2, tab3 = st.tabs(["📄 Tailored Resume", "✉️ Cover Letter", "📊 Skill Gap Analysis"])

                        with tab1:
                            st.markdown(tailored_resume)
                            with open(output_files['resume'], 'rb') as f:
                                st.download_button(
                                    "⬇️ Download Resume PDF",
                                    f.read(),
                                    file_name="tailored_resume.pdf",
                                    mime="application/pdf",
                                    use_container_width=True
                                )

                        with tab2:
                            st.markdown(cover_letter)
                            with open(output_files['cover_letter'], 'rb') as f:
                                st.download_button(
                                    "⬇️ Download Cover Letter PDF",
                                    f.read(),
                                    file_name="cover_letter.pdf",
                                    mime="application/pdf",
                                    use_container_width=True
                                )

                        with tab3:
                            st.markdown(skill_gap_analysis)
                            with open(output_files['analysis'], 'rb') as f:
                                st.download_button(
                                    "⬇️ Download Analysis PDF",
                                    f.read(),
                                    file_name="skill_gap_analysis.pdf",
                                    mime="application/pdf",
                                    use_container_width=True
                                )

                # Cleanup temp files
                os.unlink(resume_path)
                os.unlink(jd_path)

        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
            st.exception(e)

elif (tailor_button or analyze_only):
    st.warning("⚠️ Please upload both your resume and job description")

# Footer
st.divider()
st.markdown("""
<div style='text-align: center; color: #7F8C8D; padding: 1rem;'>
    <p>Built with LangChain • Powered by Groq & OpenAI</p>
</div>
""", unsafe_allow_html=True)
