import unittest
from selection import select,context_for
class Tests(unittest.TestCase):
 def test_selection(self):
  corpus={f'{b} 1:1':'A sufficiently long passage for testing only.' for b in ['Matthew','Luke','Romans','Genesis']}
  result=select(corpus,[],{}, {'Matthew 1:1'},3,'test')
  self.assertEqual(len(result),3); self.assertNotIn('Matthew 1:1',[x[0] for x in result])
 def test_context(self):
  self.assertEqual(context_for('John 1:1',{})[1],'book')
  self.assertEqual(context_for('John 1:1',{'John 1:1':'note'}),('note','passage'))
if __name__=='__main__':unittest.main()
