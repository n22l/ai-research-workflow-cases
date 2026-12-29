from lesson import auc,describe,runs,example,changed
import unittest
class Course(unittest.TestCase):
    def test_placeholder(self):
        self.assertIn('placeholder',describe(runs()[0]))
    def test_cov(self):
        self.assertIn('covstep_successful false',describe(runs()[1]))
    def test_message(self):
        self.assertIn('warning_messages: 1',describe(runs()[1]))
    def test_tuple(self):
        self.assertIn('warnings: 1',describe(dict(runs()[1],warnings=('w',))))
    def test_missing(self):
        x=runs()[1];del x['warnings']
        self.assertIn('warnings unknown',describe(x))
    def test_version(self):
        self.assertIn('outside',describe(dict(runs()[0],version='other')))
    def test_id(self):
        with self.assertRaises(ValueError):describe({})
    def test_known(self):
        self.assertEqual(auc(example),8)
    def test_units_order(self):
        self.assertEqual(auc(changed),8)
    def test_scale(self):
        self.assertEqual(auc([(t,2*c,u) for t,c,u in example]),16)
    def test_duplicate(self):
        with self.assertRaises(ValueError):auc(example*2)
    def test_units(self):
        with self.assertRaises(ValueError):auc([(0,1,'x'),example[1]])

    def test_method(self):
        self.assertAlmostEqual(auc(example,'lin_up_log_down'),7.77078016356)
    def test_transfer(self):
        self.assertAlmostEqual(auc(changed,'lin_up_log_down'),7.77078016356)
    def test_zero_boundary(self):
        self.assertEqual(auc([(0,4,'mg/L'),(1,0,'mg/L')],'lin_up_log_down'),2)
    def test_invalid_method(self):
        with self.assertRaises(ValueError):auc(example,'unknown')
