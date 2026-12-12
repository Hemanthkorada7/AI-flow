import unittest
from factory.__main__ import task,validate
class TestFactory(unittest.TestCase):
 def test_valid(self):validate({'tasks':[task('A','P01','A',[],['ok'])]})
 def test_cycle(self):
  with self.assertRaises(AssertionError):validate({'tasks':[task('A','P01','A',['A'],['ok'])]})
 def test_missing_dependency(self):
  with self.assertRaises(AssertionError):validate({'tasks':[task('A','P01','A',['B'],['ok'])]})
 def test_completion(self):
  t=task('A','P01','A',[],['ok']);t['status']='COMPLETED'
  with self.assertRaises(AssertionError):validate({'tasks':[t]})
