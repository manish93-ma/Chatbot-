import google.generativeai as genai
from dotenv import load_dotenv
import os
load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")

genai.configure(api_key=api_key)
# Create the Gemini model
model = genai.GenerativeModel(model_name= 'gemini-1.5-flash')

def chat_with_gemini(prompt, chat_session=None):
    if chat_session is None:
        chat_session = model.start_chat(history=[])
    
    response = chat_session.send_message(prompt)
    return response.text, chat_session

if __name__ == "__main__":
    chat = None
    while True:
        user_input = input("You: ")
        if user_input.lower() in ["quit", "exit", "bye"]:
            print("Chatbot: Goodbye!")
            break
        response, chat = chat_with_gemini(user_input, chat)
        print("Chatbot:", response)


# myenv\Scripts\activate

# python main.py