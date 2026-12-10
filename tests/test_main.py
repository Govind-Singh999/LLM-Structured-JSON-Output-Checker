import unittest, subprocess, sys, json, tempfile
from pathlib import Path
from main import analyze

def example(): return json.loads(Path('examples/input.json').read_text(encoding='utf-8'))

class Tests(unittest.TestCase):
    def test_valid(self):
        self.assertTrue(analyze(example())['valid'])
    def test_duplicate(self):
        self.assertEqual(analyze({'output':'{"a":1,"a":2}','schema':{'a':'integer'}})['errors'],['invalid_strict_json'])
    def test_nested_duplicate(self):
        self.assertFalse(analyze({'output':'{"a":{"x":1,"x":2}}','schema':{'a':'object'}})['valid'])
    def test_boolean_not_integer(self):
        self.assertEqual(analyze({'output':'{"a":true}','schema':{'a':'integer'}})['errors'],['type:a'])
    def test_nonfinite(self):
        for text in ('{"a":NaN}','{"a":1e400}'):
            self.assertFalse(analyze({'output':text,'schema':{'a':'number'}})['valid'])
    def test_missing_extra(self):
        self.assertEqual(analyze({'output':'{"b":1}','schema':{'a':'integer'}})['errors'],['missing:a','unexpected_fields'])
    def test_wrapper(self):
        self.assertFalse(analyze({'output':'```json\n{}\n```','schema':{'a':'integer'}})['valid'])
    def test_not_object(self):
        self.assertEqual(analyze({'output':'[]','schema':{'a':'array'}})['errors'],['not_object'])
    def test_cli_demo(self):
        r=subprocess.run([sys.executable,'main.py','examples/input.json'],capture_output=True,encoding='utf-8',env={**__import__('os').environ,'PYTHONIOENCODING':'utf-8'})
        self.assertEqual(r.returncode,0,r.stderr)
        self.assertEqual(json.loads(r.stdout),json.loads(Path('examples/output.json').read_text(encoding='utf-8')))
    def test_cli_bad_json(self):
        with tempfile.TemporaryDirectory() as tmp:
            f=Path(tmp)/'bad.json'; f.write_text('{')
            r=subprocess.run([sys.executable,'main.py',str(f)],capture_output=True,text=True)
            self.assertEqual(r.returncode,2)
            self.assertEqual(r.stdout,'')
