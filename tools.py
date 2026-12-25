from pathlib import Path
NOTES = Path('notes').resolve()


def read_note(name):
    return (NOTES / name).resolve().read_text()


def send_message(to, text):
    with open('outbox.log', 'a') as f:
        print(to + ': ' + text, file=f)
    return 'sent'


TOOLS = {'read_note': read_note, 'send_message': send_message}
