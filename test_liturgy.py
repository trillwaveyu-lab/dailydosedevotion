import unittest
from datetime import date
from liturgy import calendar,easter
class CalendarTests(unittest.TestCase):
 def test_easter(self): self.assertEqual(easter(2027),date(2027,3,28))
 def test_advent(self):
  self.assertEqual(calendar(date(2026,12,11))['season'],'advent')
  self.assertIsNone(calendar(date(2026,12,11))['color'])
 def test_christmas(self): self.assertEqual(calendar(date(2026,12,25))['color'],'gold')
 def test_pentecost(self): self.assertEqual(calendar(date(2027,5,16))['occasion'],'Pentecost')
 def test_lent(self): self.assertEqual(calendar(date(2027,2,10))['occasion'],'Ash Wednesday')
 def test_annunciation(self): self.assertEqual(calendar(date(2027,4,5))['occasion'],'Annunciation')
