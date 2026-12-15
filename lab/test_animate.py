"""Regression tests for the rendered frames. No third-party dependencies."""

from math import comb, cos, pi
import unittest
from xml.etree import ElementTree as ET

from animate import CONTROL, charts, levels


class Charts(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.images = {k: ET.fromstring(v) for k, v in charts().items()}

    def test_self_contained(self):
        for svg in self.images.values():
            self.assertTrue(svg.find('{*}title').text)
            self.assertTrue(svg.find('{*}desc').text)
            self.assertIn('prefers-reduced-motion', svg.find('{*}style').text)
            self.assertIsNotNone(svg.find('.//{*}g[@class="still"]'))
            self.assertIsNotNone(svg.find('.//{*}g[@class="motion"]'))
            for tag in svg.iter():
                self.assertNotIn(tag.tag.split('}')[-1], ('script', 'image', 'foreignObject'))
                self.assertFalse(any(k.endswith('href') for k in tag.attrib))

    def test_buyer_counts(self):
        svg = self.images['repeat-buyers.svg']
        samples = svg.findall('{*}g[@class="sample"]')
        deltas = [int(g.find('{*}text').text) for g in samples]
        self.assertEqual(deltas, [-2, 1, -1, -21, -3, -2, 11, -9, 5, 3])
        groups = svg.findall('{*}g[@class="motion"]/{*}g')
        data = [[int(t.text.replace(',', '')) for t in g.iterfind('.//{*}text')] for g in groups]
        self.assertEqual(data[3], [511, 375, 396])
        self.assertEqual(data[6], [895, 591, 580])
        self.assertEqual([b - f for n, b, f in data], deltas)
        focus = svg.find('.//{*}animateTransform')
        shown = [g.find('{*}animate').get('values').split(';') for g in groups]
        offsets = focus.get('values').split(';')
        self.assertEqual(len(shown), 10)
        for mask in shown:
            self.assertEqual(len(mask), len(offsets))
            self.assertIn('1', mask)
        for i, offset in enumerate(offsets):
            visible = [j for j, mask in enumerate(shown) if mask[i] == '1']
            self.assertEqual(len(visible), 1)
            j = visible[0]
            x = samples[j].findall('{*}text')[-1].get('x')
            self.assertEqual(offset, f'{x} 0')

    def test_bezier_against_bernstein_polynomial(self):
        self.assertEqual(list(levels(.5))[-1], ((388.75, 140),))
        svg = self.images['bezier.svg']
        tip = svg.find('.//{*}g[@class="motion"]/{*}circle[@r="11"]')
        for dim, child in enumerate(tip):
            values = list(map(float, child.get('values').split(';')))
            self.assertEqual(len(values), 121)
            for k, value in enumerate(values):
                t = (1 - cos(pi * k / 60)) / 2
                b = sum(comb(3, j) * (1-t)**(3-j) * t**j * p[dim]
                        for j, p in enumerate(CONTROL))
                plotted = (360, 36)[dim] + (b - (80, 60)[dim]) * .84
                self.assertAlmostEqual(value, plotted, delta=.00501)


if __name__ == '__main__':
    unittest.main()
