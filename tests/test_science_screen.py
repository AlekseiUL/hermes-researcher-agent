import copy
import importlib.util
import json
from pathlib import Path
import unittest

BASE = Path(__file__).resolve().parents[1] / 'evals' / 'regression-v1'
spec = importlib.util.spec_from_file_location('screen_grade', BASE / 'grade_science.py')
assert spec is not None and spec.loader is not None
grade = importlib.util.module_from_spec(spec)
spec.loader.exec_module(grade)


class ScienceScreen(unittest.TestCase):
    def test_attribution_and_missing_evidence(self):
        case = json.loads((BASE / 'science-screen.json').read_text())
        good = {'M': dict(decision='exclude', location='v2 Methods §4', reason='Only Nova was run.'),
                'P': dict(decision='include', location='v1 Results §2', reason='The authors measured Atlas.'),
                'S': dict(decision='unclear', location='v1 Abstract ¶1', reason='No run or outcome reported.')}
        self.assertEqual(grade.errors(case, good), [])
        for key, field, value in [('M', 'decision', 'include'), ('S', 'decision', 'exclude'), ('P', 'location', 'abstract'), ('S', 'reason', '')]:
            wrong = copy.deepcopy(good)
            wrong[key][field] = value
            self.assertEqual(grade.errors(case, wrong), [key])
        self.assertTrue(grade.errors(case, {'P': good['P']}))
