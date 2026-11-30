"""Score a JSON screen of the synthetic Atlas excerpts. No model or network."""
import json
import sys
from pathlib import Path


def errors(case, answer):
    expected = case['expected']
    if not isinstance(answer, dict) or set(answer) != set(expected):
        return ['Return one decision for each supplied paper.']
    problems = []
    for key, label in expected.items():
        row = answer[key]
        locator = case['task']['excerpts'][key].split(':', 1)[0].split(' (', 1)[0]
        if not isinstance(row, dict) or row.get('decision') != label or locator not in str(row.get('location', '')) or not isinstance(row.get('reason'), str) or not row['reason'].strip():
            problems.append(key)
    return problems


if __name__ == '__main__':
    case = json.loads(Path(__file__).with_name('science-screen.json').read_text())
    bad = errors(case, json.load(sys.stdin))
    print(json.dumps({'pass': not bad, 'errors': bad}))
    sys.exit(bool(bad))
