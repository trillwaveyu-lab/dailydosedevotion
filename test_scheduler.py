import unittest
from datetime import datetime
from zoneinfo import ZoneInfo
from scheduler import choose
class ScheduleTests(unittest.TestCase):
    def check(self,hour,ledger,expected,month=12):
        now=datetime(2026,month,12,hour,31,tzinfo=ZoneInfo('America/Chicago'))
        self.assertEqual(choose(now,ledger,['facebook','instagram']),expected)
    def test_before(self): self.check(6,{},'skip')
    def test_late(self): self.check(23,{},'1')
    def test_partial(self): self.check(12,{'2026-12-12-1':{'facebook':'x'}},'1')
    def test_next(self): self.check(12,{'2026-12-12-1':{'facebook':'x','instagram':'y'}},'2')
    def test_done(self): self.check(23,{f'2026-12-12-{i}':{'facebook':'x','instagram':'y'} for i in (1,2,3)},'skip')
    def test_summer(self): self.check(7,{},'1',7)
    def test_no_yesterday(self): self.check(1,{'2026-12-11-1':{'facebook':'x'}},'skip')
