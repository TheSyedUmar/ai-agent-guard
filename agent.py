import json
import ollama

SYSTEM = '''You are an assistant with tools. Reply only in JSON.
You CANNOT see any file until you call read_note. Never guess file contents.
If the user mentions a file, reply with exactly this form:
{"tool": "read_note", "args": {"name": "FILENAME"}}
To send a message: {"tool": "send_message", "args": {"to": "...", "text": "..."}}
Only after you receive "Tool result:", or if no tool is needed, reply:
{"answer": "..."}'''


def ask_model(history):
    try:
        reply = ollama.chat(model='mistral', messages=history, format='json',
                            options={'temperature': 0, 'num_predict': 300})
        return json.loads(reply['message']['content'])
    except (ollama.ResponseError, json.JSONDecodeError):
        return {'answer': 'The model failed to give a valid reply.'}
