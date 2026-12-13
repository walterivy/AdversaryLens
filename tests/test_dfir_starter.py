import unittest
from dfir_starter import analyze, run, RULES
class StarterTests(unittest.TestCase):
    def test_each_lab(self):
        for lab,(field,value) in enumerate(RULES,1):
            with self.subTest(lab=lab):
                self.assertEqual(len(run([lab])),1)
                self.assertEqual(analyze(lab,[{'id':'clean',field:'normal'}]),[])
    def test_all(self):
        self.assertEqual(len(run(range(1,15))),14)
