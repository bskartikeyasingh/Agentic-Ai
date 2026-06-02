#ai agent with groq ai model
#pip install groq
from groq import Groq
class AIGROQAgent:
    def __init__(self,api_key,model_name="llama-3.3-70b-versatile"):
        #initialize groq client
        self.client=Groq(api_key=api_key)
        self.model_name=model_name
    def generate_response(self,prompt):
        #generate response using groq client
        response=self.client.chat.completions.create(
            model=self.model_name,
            messages=[{"role":"user","content":prompt}],
            temperature=0.7,
            max_tokens=1024
        )
        return response.choices[0].message.content
    
    def execute_task(self,task_details):
        task_prompt=f"""
        Your an autonomous agenticAI.
        Task
        {task_details}
        Provide the solve this task step-by-step
        """
        return self.generate_response(task_prompt)
    
    def learn_from_experience(self,experience_details):
        learning_prompt=f"""
        You are an autonomus AI
        Analyze the following experience
        and provide insights for improvements
        {experience_details}
        Reflect on this experience and provide insights for improvements
        """
        return self.generate_response(learning_prompt)

if __name__=="__main__":
    API_Key=""
    agent=AIGROQAgent(API_Key)

    #prompt=input("Enter your prompt :")
    #responce=agent.generate_responce(prompt)
    #print("AI Response",response)
    #prompt1="provide the top three bike companies list with details"
    #response1=agent.generate_response(prompt)
    #print("Ai Respone:",response1)

    prompt2="Students enjoyed hands-on AI demo but struggled with R lang set"
    response2=agent.learn_from_experience(prompt2)
    print("AI Learning Responses :",response2)