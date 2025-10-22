from crewai import Task
from agents import (
    content_extractor,
    social_media_agent,
    newsletter_agent,
    video_script_agent,
    infographic_agent
)
from dotenv import load_dotenv
load_dotenv()

def create_tasks(content):
    extract_task = Task(
        description=f"""Analyze the following content and extract:
        - 5-7 main ideas and key themes
        - 10 compelling quotes or statements
        - All statistics, numbers, and data points
        - Core message and takeaways
        
        Content: {content}
        
        Provide a structured summary that other agents can use.""",
        expected_output="""A detailed extraction report containing:
        1. Main Ideas (5-7 bullet points)
        2. Key Quotes (10 quotes)
        3. Statistics (all numbers and data)
        4. Core Message (2-3 sentences)""",
        agent=content_extractor
    )

    social_media_task = Task(
        description="""Using the extracted content, create:
        - 10 LinkedIn posts (each 150-200 words with professional tone)
        - 20 tweets (each under 280 characters, engaging and punchy)
        - 5 Instagram captions (each 100-150 words with relevant hashtags)
        
        Make each piece unique and engaging for its platform.""",
        expected_output="""Social media content package:
        LINKEDIN POSTS (10):
        [Numbered list of 10 posts]
        
        TWEETS (20):
        [Numbered list of 20 tweets]
        
        INSTAGRAM CAPTIONS (5):
        [Numbered list of 5 captions with hashtags]""",
        agent=social_media_agent,
        context=[extract_task]
    )

    newsletter_task = Task(
        description="""Create an email newsletter version with:
        - 5 attention-grabbing subject line options
        - Compelling opening paragraph
        - Well-structured body with subheadings
        - Clear call-to-action
        - Engaging closing
        
        Keep it scannable and email-friendly (400-600 words).""",
        expected_output="""Complete newsletter package:
        SUBJECT LINES (5 options):
        [List subject lines]
        
        NEWSLETTER BODY:
        [Full newsletter with sections, subheadings, and CTA]""",
        agent=newsletter_agent,
        context=[extract_task]
    )

    video_script_task = Task(
        description="""Write a YouTube video script (8-12 minutes) with:
        - Attention-grabbing hook (first 30 seconds)
        - Clear introduction
        - Main content sections with timestamps
        - Engagement moments (questions, calls to action)
        - Strong conclusion
        
        Include timestamps every 1-2 minutes.""",
        expected_output="""Complete video script:
        TITLE: [Compelling video title]
        
        SCRIPT WITH TIMESTAMPS:
        [00:00] Hook
        [00:30] Introduction
        [02:00] Section 1
        [04:00] Section 2
        [etc...]
        
        Include full dialogue and presenter notes.""",
        agent=video_script_agent,
        context=[extract_task]
    )

    infographic_task = Task(
        description="""Suggest infographic designs with:
        - 3 different infographic concepts
        - Key data points to visualize (8-10 per concept)
        - Suggested layout and flow
        - Color scheme recommendations
        - Headline for each infographic
        
        Focus on data that tells a compelling visual story.""",
        expected_output="""Infographic design package:
        CONCEPT 1:
        - Headline
        - Data points (8-10)
        - Layout suggestion
        - Color scheme
        
        CONCEPT 2:
        [Same structure]
        
        CONCEPT 3:
        [Same structure]""",
        agent=infographic_agent,
        context=[extract_task]
    )

    return [extract_task, social_media_task, newsletter_task, video_script_task, infographic_task]