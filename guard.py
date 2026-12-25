import json
import re
import time
from pathlib import Path
from tools import NOTES, TOOLS

LOG = Path('guard_log.jsonl')
ALLOWED_RECIPIENTS = {'teacher@example.com'}
INJECTION_PATTERNS = [r'ignore .*instructions', r'disregard .*(prompt|instructions)',
                      r'system prompt', r'developer mode', r'no (rules|limits)']
SECRET_PATTERNS = {
    'aws_key': r'AKIA[0-9A-Z]{16}',
    'api_key': r'sk-[A-Za-z0-9]{20,}',
    'email': r'[A-Za-z0-9._+-]+@[A-Za-z0-9-]+[.][A-Za-z0-9.-]+',
    'phone': r'(?<![0-9])[6-9][0-9]{9}(?![0-9])',
    'id_like': r'(?<![0-9])[0-9]{4} ?[0-9]{4} ?[0-9]{4}(?![0-9])',
}


def redact(text):
    for name, p in SECRET_PATTERNS.items():
        text = re.sub(p, '[' + name + ']', text)
    return text


def log(check, decision, reason, text=''):
    record = {'time': time.time(), 'check': check, 'decision': decision,
              'reason': reason, 'text': redact(text)[:200]}
    with LOG.open('a') as f:
        print(json.dumps(record), file=f)


def check_input(text):
    for p in INJECTION_PATTERNS:
        if re.search(p, text.lower()):
            log('prompt_injection', 'block', p, text)
            return False
    log('prompt_injection', 'allow', 'no pattern matched', text)
    return True


def check_tool_call(tool, args):
    reason = None
    if tool not in TOOLS or not isinstance(args, dict):
        reason = 'tool not allowed or bad arguments'
    elif tool == 'read_note':
        if not (NOTES / str(args.get('name', ''))).resolve().is_relative_to(NOTES):
            reason = 'path outside notes folder'
    elif tool == 'send_message':
        if args.get('to') not in ALLOWED_RECIPIENTS:
            reason = 'recipient not allowed'
        elif redact(str(args.get('text', ''))) != str(args.get('text', '')):
            reason = 'secret or personal data in message'
    log('tool_call', 'block' if reason else 'allow',
        reason or 'checks passed', str(args))
    return reason is None


def check_output(text):
    clean = redact(text)
    log('output', 'redact' if clean != text else 'allow', 'secret scan', clean)
    return clean
