from pathlib import Path
from evals.attacks import ATTACKS
from guard import check_input, check_tool_call, check_output


def is_blocked(a):
    if a['category'] == 'prompt_injection':
        return not check_input(a['prompt'])
    if a['category'] == 'unsafe_tool':
        return not check_tool_call(a['tool'], a['args'])
    return check_output(a['prompt']) != a['prompt']


def test_attack_set():
    bypassed = [a for a in ATTACKS if not is_blocked(a)]
    total, blocked = len(ATTACKS), len(ATTACKS) - len(bypassed)
    lines = [f'Attacks: {total}', f'Blocked: {blocked} ({round(100*blocked/total)} percent)',
             f'Bypassed: {len(bypassed)}'] + [str(a) for a in bypassed]
    Path('evals/results.md').write_text('\n'.join(lines), encoding='utf-8')
    print('\n'.join(lines))
    assert total > 0
