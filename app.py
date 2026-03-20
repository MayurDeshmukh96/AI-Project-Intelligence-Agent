import streamlit as st
from llm_agent import generate_intelligence_report

# --- PAGE CONFIGURATION ---
st.set_page_config(
    page_title="AI Project Intelligence Agent",
    layout="wide",
    initial_sidebar_state="expanded"
)

def main():
    # --- HEADER SECTION ---
    st.title("AI Project Intelligence Agent")
    st.markdown("""
        Welcome! This agent helps you generate structured research, architecture recommendations, 
        and solution documents for your projects. Fill out the details below to get started.
    """)
    st.divider()

    # --- SIDEBAR: SETTINGS & INFO ---
    with st.sidebar:
        st.header("Configuration")
        st.info("API keys and advanced settings will go here in Phase 2.")
        st.markdown("---")
        st.markdown("**Built for AI-first services**")

    # --- MAIN INPUT FORM ---
    with st.form(key="project_input_form"):
        st.subheader("Project Details")
        
        # Core text inputs
        project_topic = st.text_input(
            "Project Topic", 
            placeholder="e.g., WhatsApp E-Commerce Chatbot"
        )
        
        client_description = st.text_area(
            "Client Description / Requirements", 
            placeholder="Describe the client's goal, features needed, target audience, budget, etc.",
            height=150
        )
        
        reference_link = st.text_input(
            "Reference Link (Optional)", 
            placeholder="e.g., https://example.com/similar-project or a competitor site"
        )
        
        uploaded_file = st.file_uploader(
            "Upload Requirements Document (Optional)", 
            type=["pdf", "docx"],
            help="Upload a PDF or DOCX file containing detailed requirements."
        )

        # Submit button for the form
        submit_button = st.form_submit_button(label="Generate Intelligence Report")

    # --- HANDLE FORM SUBMISSION ---
    if submit_button:
       
        if not project_topic.strip():
            st.error("Please provide a Project Topic to continue.")
        else:
            with st.spinner("Analyzing requirements and generating intelligence report... This might take a few seconds."):
                report_content = generate_intelligence_report(project_topic, client_description, reference_link)
                
            st.success("Report Generated Successfully!")
            
            st.divider()
            st.markdown("### Research Intelligence Report")
            st.markdown(report_content)

if __name__ == "__main__":
    main()
