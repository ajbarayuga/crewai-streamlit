import streamlit as st
from crewai import Crew, Process
from tasks import create_tasks
import requests
from bs4 import BeautifulSoup
import os
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

st.set_page_config(
    page_title="Content Transformation Crew",
    page_icon="🚀",
    layout="wide"
)

def extract_content_from_url(url):
    """Extract main content from URL"""
    try:
        headers = {
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        }
        response = requests.get(url, headers=headers, timeout=10)
        response.raise_for_status()
        
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Remove script and style elements
        for script in soup(["script", "style", "nav", "footer", "header"]):
            script.decompose()
        
        # Get text
        text = soup.get_text()
        lines = (line.strip() for line in text.splitlines())
        chunks = (phrase.strip() for line in lines for phrase in line.split("  "))
        text = ' '.join(chunk for chunk in chunks if chunk)
        
        return text[:15000]  # Limit to avoid token issues
    except Exception as e:
        st.error(f"Error fetching URL: {str(e)}")
        return None

def main():
    st.title("🚀 Content Transformation Crew")
    st.markdown("### Transform one piece of content into 30+ repurposed assets")
    
    # Check for API key in environment
    api_key = os.getenv("OPENAI_API_KEY")
    
    if not api_key:
        st.error("❌ OpenAI API Key not found!")
        st.info("""
        Please set your OpenAI API key in the `.env` file:
        
        1. Create a file named `.env` in the project directory
        2. Add this line: `OPENAI_API_KEY=your_api_key_here`
        3. Replace `your_api_key_here` with your actual API key
        4. Restart the application
        """)
        st.stop()
    
    # Display output info
    st.info("""
    📊 **Output Includes:**
    - 10 LinkedIn Posts
    - 20 Tweets
    - 5 Instagram Captions
    - 1 Newsletter
    - 1 Video Script
    - 3 Infographic Concepts
    
    **Total: 30+ pieces!**
    """)
    
    st.markdown("---")
    
    # Main content area
    tab1, tab2 = st.tabs(["📝 URL Input", "✍️ Text Input"])
    
    with tab1:
        st.markdown("#### Paste your blog post or article URL")
        url = st.text_input("URL", placeholder="https://example.com/blog-post")
        url_button = st.button("🔄 Transform from URL", type="primary", use_container_width=True)
        
        if url_button:
            if url:
                with st.spinner("Extracting content from URL..."):
                    content = extract_content_from_url(url)
                
                if content:
                    st.success(f"✅ Extracted {len(content)} characters")
                    process_content(content)
            else:
                st.warning("Please enter a URL")
    
    with tab2:
        st.markdown("#### Paste your article or blog post text")
        text_input = st.text_area(
            "Content",
            height=300,
            placeholder="Paste your article content here..."
        )
        text_button = st.button("🔄 Transform from Text", type="primary", use_container_width=True)
        
        if text_button:
            if text_input:
                process_content(text_input[:15000])
            else:
                st.warning("Please enter some content")

def process_content(content):
    """Process content through the crew"""
    st.markdown("---")
    st.markdown("## 🎬 Processing Content...")
    
    progress_bar = st.progress(0)
    status_text = st.empty()
    
    try:
        # Create tasks
        status_text.text("Creating tasks...")
        progress_bar.progress(10)
        tasks = create_tasks(content)
        
        # Create crew
        status_text.text("Assembling crew...")
        progress_bar.progress(20)
        
        from agents import (
            content_extractor,
            social_media_agent,
            newsletter_agent,
            video_script_agent,
            infographic_agent
        )
        
        crew = Crew(
            agents=[
                content_extractor,
                social_media_agent,
                newsletter_agent,
                video_script_agent,
                infographic_agent
            ],
            tasks=tasks,
            process=Process.sequential,
            verbose=True
        )
        
        # Execute
        status_text.text("Running content transformation (this may take 2-3 minutes)...")
        progress_bar.progress(30)
        
        result = crew.kickoff()
        
        progress_bar.progress(100)
        status_text.text("✅ Transformation complete!")
        
        # Display results
        display_results(result)
        
    except Exception as e:
        st.error(f"An error occurred: {str(e)}")
        st.info("Make sure your OpenAI API key is valid and has sufficient credits.")

def display_results(result):
    """Display the results in organized tabs"""
    st.markdown("---")
    st.markdown("## 📦 Your Repurposed Content")
    
    # Convert result to string if needed
    result_text = str(result)
    
    tab1, tab2, tab3, tab4, tab5, tab6 = st.tabs([
        "📋 Overview",
        "💼 LinkedIn",
        "🐦 Twitter", 
        "📸 Instagram",
        "📧 Newsletter",
        "🎥 Video & Infographics"
    ])
    
    with tab1:
        st.markdown("### 🎉 Success! Here's what was created:")
        st.info("""
        ✅ 10 LinkedIn Posts
        ✅ 20 Tweets  
        ✅ 5 Instagram Captions
        ✅ 1 Email Newsletter
        ✅ 1 YouTube Video Script
        ✅ 3 Infographic Concepts
        
        **Total: 30+ repurposed content pieces!**
        """)
        
        # Download button
        st.download_button(
            label="📥 Download All Content",
            data=result_text,
            file_name="repurposed_content.txt",
            mime="text/plain"
        )
    
    with tab2:
        st.markdown("### 💼 LinkedIn Posts")
        st.markdown(result_text)
    
    with tab3:
        st.markdown("### 🐦 Twitter/X Posts")
        st.markdown(result_text)
    
    with tab4:
        st.markdown("### 📸 Instagram Captions")
        st.markdown(result_text)
    
    with tab5:
        st.markdown("### 📧 Email Newsletter")
        st.markdown(result_text)
    
    with tab6:
        st.markdown("### 🎥 Video Script & Infographics")
        st.markdown(result_text)

if __name__ == "__main__":
    main()