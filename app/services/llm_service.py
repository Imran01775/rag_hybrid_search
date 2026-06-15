from openai import OpenAI

class LLMService:
    def retrive_llm_service_response(question:str,context:str):
        prompt = f"""
        Answer only use this context
        Context :
        {context}
        Question:
        {question}
        """
        
        client = OpenAI(
            
            base_url="https://api.groq.com/openai/v1"
        )
        
        response = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages = [
                {
                    "role" : "user",
                    "content" : prompt
                }
            ]
        )
    
        return response.choices[0].message.content
        
    
    