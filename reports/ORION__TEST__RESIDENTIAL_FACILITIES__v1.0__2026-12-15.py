"""Residential inventory tests. No occupants or live assignments created."""
import json
import math
from pathlib import Path
import unittest

plan = json.loads((Path(__file__).resolve().parents[1]/'canon/L1/station/ORION__PLAN__RESIDENTIAL_FACILITIES__v1.0__2026-12-15.json').read_text())
rooms = {(row, sector, number)
         for row in plan['rows'] for sector in plan['residential_sectors']
         for number in range(1, plan['cabins_per_row_per_residential_sector']+1)}


def margin(held, arriving, closed=()):
    return len(rooms.difference(closed)) - held - arriving


class Housing(unittest.TestCase):
    def test_inventory(self):
        self.assertEqual(len(rooms), plan['private_cabins'])
        self.assertEqual(len(rooms), 112)
        self.assertEqual(plan['occupants_per_cabin'], 1)
        self.assertIsNone(plan['current_occupancy'])
        self.assertEqual(set(map(int, plan['service_sectors'])),
                         set(range(8))-set(plan['residential_sectors']))

    def test_rotation(self):
        self.assertEqual([margin(h, 24) for h in (42, 45, 51, 78)], [46, 43, 37, 10])
        self.assertEqual(margin(150, 0), -38)

    def test_loss(self):
        for sector in plan['residential_sectors']:
            closed = {r for r in rooms if r[1] == sector}
            self.assertEqual(margin(78, 24, closed), -18)
            self.assertEqual(margin(78, 6, closed), 0)
            self.assertEqual(margin(78, 24, sorted(closed)[:10]), 0)
            self.assertEqual(margin(78, 24, sorted(closed)[:11]), -1)
            self.assertEqual(margin(78, 24, [r for r in closed if r[0]=='A']), -4)

    def test_geometry(self):
        t = plan['engineering_trial']
        r, h = t['radius_m'], t['radial_height_m']
        width = 2*t['row_depth_m']+t['central_passage_m']
        self.assertEqual(width, 11)
        self.assertAlmostEqual(r*(math.tau*t['rpm']/60)**2/9.80665, .3, places=3)
        self.assertGreater(math.tau*r/8 - t['floor_pitch_m']*14, 10.6)
        self.assertGreater(t['floor_pitch_m']*(r-h)/r, 2.88)
        wheel = math.pi*(r*r-(r-h)**2)*width
        partial = t['prior_partial_m3']-t['replaced_wheel_m3']+wheel
        self.assertAlmostEqual(t['comparison_m3']-partial, 502.39, places=2)


if __name__ == '__main__':
    unittest.main()
