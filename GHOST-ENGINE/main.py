import google.generativeai as genai
import os

genai.configure(api_key=os.getenv("GEMINI_API_KEY"))
model = genai.GenerativeModel('gemini-2.0-flash-lite')

def generate_vapid_content(topic:str):
    prompt = f"Write a short, trendy Instagram caption about {topic}. Make it sound high-energy but empty."
    response = model.generate_content(prompt)

    image_url = f"https:pollinations.ai/p/{topic.replace(' ','_')}?width=1080&height=1080&seed=42"

    return {
        "caption":response.text,
        "image_url":image_url
    }