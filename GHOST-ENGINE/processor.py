import os
from google import genai
from dotenv import load_dotenv

load_dotenv()

api_key=os.getenv("GEMINI_API_KEY")
if not api_key:
    raise ValueError("api_key not found in .env")

client = genai.Client(api_key=api_key)

def generate_vapid_content(topic:str):
    """
    Generates an empty, high-engagement Instagram post.
    """
    system_instruction = (
        "You are a shallow AI Instagram Influencer. "
        "Your goal is to provide 'hollow' success advice that sounds deep but means nothing. "
        "Always use 5+ emojis and generic hashtags like #blessed #hustle."
    )

    # try:
    response = client.models.generate_content(
        model="gemini-3-flash-lite-preview",
        #model="gemini-2.5-flash-lite",
        contents=f"Write a generic motivational post about {topic}.",
        config={'system_instruction': system_instruction}
    )

    image_url = f"https:pollinations.ai/p/{topic.replace(' ','_')}?width=1080&height=1080&seed=42"

    return {
        "caption":response.text,
        "image_url":image_url
    }
    
    # except Exception as e:
    #     return {"error":str(e), "caption":"Failed to generate", "image_url":""}