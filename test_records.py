import unittest
from read_input import read_input


class RecordsTest(unittest.TestCase):
    def test_scene_inputs(self):
        '方向触点早于压差信号，气团体积与振动高值交叠。'
        _, r = read_input()
        self.assertLess(r['events'][2]['tick'],r['events'][4]['tick'])
        self.assertLess(r['events'][6]['range'][0],r['bench']['airFront'][0])
        self.assertGreaterEqual(r['events'][8]['range'][0],r['bench']['airFront'][1])
