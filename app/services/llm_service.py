from openai import OpenAI

class LLMService:
    def retrive_llm_service_response(generate_prompt: str):
        client = OpenAI(
            
            base_url="https://api.groq.com/openai/v1"
        )
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages = [
                {
                    "role" : "user",
                    "content" : generate_prompt
                }
            ]
        )
    
        return response.choices[0].message.content
        
    
    