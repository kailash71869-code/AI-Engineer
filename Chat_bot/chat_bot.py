import os
import dotenv
from openai import OpenAI

dotenv.load_dotenv()

llm = OpenAI(
    api_key = os.getenv('GROQ_API_KEY'),
    base_url = 'https://api.groq.com/openai/v1'
)

messages = [
    {
        'role': 'system',
        'content': '''You are a helpful assistant. Your name is Doom bot.Tntroduce yourself in the first message .give short and helpful answers..'''
    } 
]


def bot(message):
    """Send a user message to the LLM and return the assistant's reply."""

    messages.append({
        'role': 'user',
        'content': message
    })
    
    response = llm.chat.completions.create(
        model = 'openai/gpt-oss-120b',
        messages = messages
    )

    response_text = response.choices[0].message.content

    messages.append({
        'role': 'assistant',
        'content': response_text
    })

    return response_text


def chat():
     while True:
            """Prompt the user for input and print the chatbot's response."""
            user_input = input('Ask something: (type "q" to terminate): ').strip().lower()
            if user_input == "q":
                print('Good Luck')
                break
            bot_anser = bot(user_input)
            print(bot_anser)


def main(): 
   chat()

if __name__ == "__main__":
    main()
