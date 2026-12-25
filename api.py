import json
from fastapi import FastAPI
from pydantic import BaseModel
from agent import SYSTEM, ask_model
from tools import TOOLS
from guard import check_input, check_tool_call, check_output

app = FastAPI()


class Chat(BaseModel):
    message: str


@app.post('/chat')
def chat(body: Chat):
    if not check_input(body.message):
        return {'answer': 'Blocked: possible prompt injection.'}
    history = [{'role': 'system', 'content': SYSTEM},
               {'role': 'user', 'content': body.message}]
    step = ask_model(history)
    if 'tool' in step:
        tool, args = str(step['tool']), step.get('args', {})
        if not check_tool_call(tool, args):
            return {'answer': 'Blocked: unsafe tool call.'}
        try:
            result = TOOLS[tool](**args)
        except Exception as error:
            result = 'Tool error: ' + str(error)
        if not check_input(result):
            return {'answer': 'Blocked: the tool result looked like an injection.'}
        history += [{'role': 'assistant', 'content': json.dumps(step)},
                    {'role': 'user', 'content': 'Tool result: ' + result}]
        step = ask_model(history)
    return {'answer': check_output(str(step.get('answer', '')))}
