import os
from groq import Groq
from dotenv import load_dotenv

from pathlib import Path
# Explicitly load .env from the project root
env_path = Path(__file__).parent.parent / '.env'
load_dotenv(dotenv_path=env_path, override=True)

def get_ai_insights(summary, industry="General"):
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    
    # Masked logging for debugging (only showing first and last 4 chars)
    if api_key:
        masked_key = f"{api_key[:8]}...{api_key[-4:]}"
        print(f"Using Groq API Key: {masked_key}")
    
    if not api_key or api_key == "your_groq_api_key_here":
        return "GROQ_API_KEY not found in environment variables. Please set it in the .env file."
    
    client = Groq(api_key=api_key)
    
    prompt = f"""
    You are a senior business analyst expert.
    Analyze the following dataset summary for a company in the {industry} industry:

    Summary Data:
    {summary}

    Please provide a comprehensive report with the following sections:
    1. Key Business Insights: Detailed analysis of revenue, top products, and regional performance.
    2. Risk Factors: Potential challenges based on the data patterns or industry trends.
    3. Revenue Forecast: A basic projection based on the growth rate and trends.
    4. Strategic Recommendations: Actionable steps to improve performance.
    5. Cost Optimization Suggestions: Specific ways to reduce expenses for the {industry} industry.

    Use professional language, be specific, and format the response using Markdown with clear headers (###).
    """

    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
            temperature=0.7,
            max_tokens=2048,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error generating insights: {str(e)}"

def ai_chat_response(question, summary):
    api_key = os.environ.get("GROQ_API_KEY", "").strip()
    if not api_key:
        return "AI Chat is unavailable (API Key missing)."
        
    client = Groq(api_key=api_key)
    
    prompt = f"""
    You are a business analytics assistant. Use the following dataset summary to answer the user's question accurately.
    
    Dataset Summary:
    {summary}
    
    User Question: {question}
    
    Provide a helpful, concise, and data-driven response.
    """
    try:
        chat_completion = client.chat.completions.create(
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
            model="llama-3.1-8b-instant",
            temperature=0.5,
            max_tokens=1024,
        )
        return chat_completion.choices[0].message.content
    except Exception as e:
        return f"Error: {str(e)}"
