class PromptService:
    def generate_prompt(context: [], question: str):
        contextResult = "\n".join(
            [r["comment"] for r in context]
        )
        
        prompt = f"""
        Answer only use this context
        Context :
        {contextResult}
        Question:
        {question}
        """
        return prompt
