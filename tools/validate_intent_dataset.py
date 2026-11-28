"""Validate v1 ticket labels without calling Gemini or modifying application code."""
import json
from collections import Counter
from pathlib import Path
from app.schemas.intent_schema import IntentLabel

path = Path('evaluation/all_candidate_cases_intents_v1.jsonl')
cases = [json.loads(line) for line in path.read_text(encoding='utf-8').splitlines() if line.strip()]
allowed = {label.value for label in IntentLabel}
ids = [case['id'] for case in cases]
assert len(ids) == len(set(ids)), 'Duplicate ticket IDs'
invalid = [(c['id'], c['expected_intent']) for c in cases if c['expected_intent'] not in allowed]
assert not invalid, f'Unknown labels: {invalid}'
print(f'Validated {len(cases)} tickets across {len(set(c["expected_intent"] for c in cases))} used labels.')
for label, count in sorted(Counter(c['expected_intent'] for c in cases).items()):
    print(f'  {label}: {count}')
