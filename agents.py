from crewai import Agent
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv
load_dotenv()

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0.7,
    api_key=os.getenv("OPENAI_API_KEY")
)

content_extractor = Agent(
    role="Content Extraction Specialist",
    goal="Extract key ideas, quotes, statistics, and main themes from articles and blog posts",
    backstory="""You are an expert at analyzing long-form content and identifying 
    the most valuable information. You have a talent for spotting compelling quotes, 
    important statistics, and core themes that resonate with audiences.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

social_media_agent = Agent(
    role="Social Media Content Creator",
    goal="Generate engaging social media posts optimized for LinkedIn, Twitter, and Instagram",
    backstory="""You are a social media expert who knows what makes content go viral. 
    You understand platform-specific best practices and can craft compelling hooks, 
    use relevant hashtags, and create posts that drive engagement.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

newsletter_agent = Agent(
    role="Email Newsletter Writer",
    goal="Transform content into engaging email newsletter format with compelling subject lines",
    backstory="""You are an experienced email marketer who knows how to write 
    newsletters that get opened and read. You craft attention-grabbing subject lines 
    and structure content for maximum readability in email format.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

video_script_agent = Agent(
    role="Video Script Writer",
    goal="Create compelling YouTube video scripts with timestamps and engagement hooks",
    backstory="""You are a YouTube content strategist who understands video pacing, 
    audience retention, and how to structure scripts for maximum impact. You know 
    how to create hooks, maintain interest, and include clear timestamps.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)

infographic_agent = Agent(
    role="Visual Data Designer",
    goal="Identify key data points and suggest infographic layouts for visual content",
    backstory="""You are a data visualization expert who can spot the most 
    compelling statistics and information that would work well in visual format. 
    You understand what makes infographics shareable and impactful.""",
    verbose=True,
    allow_delegation=False,
    llm=llm
)