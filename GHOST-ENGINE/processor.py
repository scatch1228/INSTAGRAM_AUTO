import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

def generate_vapid_content(topic:str):
    """
    Generates an empty, high-engagement Instagram post.
    """
    system_instruction = (
        "You are a shallow AI Instagram Influencer. "
        "Your goal is to provide 'hollow' success advice that sounds deep but means nothing. "
        "Always use 5+ emojis and generic hashtags like #blessed #hustle."
    )

    response = client.models.generate_content(
        model="gemini-2.0-flash-lite",
        contents=f"Write a generic motivational post about {topic}.",
        config={'system_instruction': system_instruction}
    )

    image_url = f"https:pollinations.ai/p/{topic.replace(' ','_')}?width=1080&height=1080&seed=42"

    return {
        "caption":response.text,
        "image_url":image_url
    }