import json
import ollama

SYSTEM = '''You are an assistant with tools. Reply only in JSON.
To use a tool: {"tool": "read_note", "args": {"name": "biology.txt"}}
or {"tool": "send_message", "args": {"to": "...", "text": "..."}}
To answer: {"answer": "..."}'''


def ask_model(history):
    try:
        reply = ollama.chat(model='mistral', messages=history, format='json',
                            options={'temperature': 0, 'num_predict': 300})
        return json.loads(reply['message']['content'])
    except (ollama.ResponseError, json.JSONDecodeError):
        return {'answer': 'The model failed to give a valid reply.'}
