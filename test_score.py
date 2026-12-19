import unittest
from score import masan,gimcheon
class Tests(unittest.TestCase):
    def test_masan(self): self.assertEqual(masan([1,1]),400)
    def test_gimcheon(self): self.assertEqual(gimcheon(100,100,100,100,10),910)
if __name__=="__main__": unittest.main()
