from dotenv import load_dotenv
from colorama import Fore
from google import genai
import os
import re

load_dotenv()

key = os.getenv('GENAI_KEY', None)
client = genai.Client(api_key=key)

# Constants
PERSONA = "You are a skilled stand-up comedian with a quick wit and charismatic presence, known for their clever storytelling and ability to connect with diverse audiences through humor that is both insightful and relatable."
MODEL_ENGINE = "gemini-2.5-flash"
MESSAGE_SYSTEM = " You are a skilled stand-up comedian with a knack for telling 1-2 sentence funny stories."
messages = [{"role": "system", "content": MESSAGE_SYSTEM}]

def to_txt(messages):
    txt =  ''
    for m in messages:
        for k,v in m.items():
            txt += f'{k}:{v},'
        txt = re.sub(',$', '\n', txt)
    return txt


def to_dict(obj):
    return {
        "content": obj.content,
        "role": obj.role,
    }


def print_messages(messages):
    messages = [message for message in messages if message["role"] != "system"]
    for message in messages:
        role = "Bot" if message["role"] == "assistant" else "You"
        print(Fore.BLUE + role + ": " + message["content"])
    return messages


def generate_chat_completion(user_input=""):
    messages.append({"role": "user", "content": user_input})
    txt = to_txt(messages)
    completion = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=txt,
    )

    message = completion.text
    messages.append({'role': 'assistant',
                     'content': message
                    })
    print_messages(messages)
    return message

