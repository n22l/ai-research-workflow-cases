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

    def test_printed_run_inventory(self):
        import subprocess
        import sys
        from lesson import ROOT
        output = subprocess.check_output(
            [sys.executable, '-B', str(ROOT / 'lesson.py')], text=True)
        lines = output.splitlines()
        self.assertCountEqual([line.split()[0] for line in lines
                               if not line.startswith(('AUC ', 'Linear-up/'))],
                              ['N1', 'M1', 'M2'])
        self.assertIn('N1 Check original log', output)
        self.assertIn('M1 covstep_successful false', output)
        self.assertIn('M2 minimization_successful false', output)

    def test_unknown_fields_remain_unknown(self):
        for key in ('minimization_successful', 'covstep_successful',
                    'warnings', 'warning_messages'):
            row = runs()[1]
            for value in (None, 'unknown'):
                row[key] = value
                self.assertIn(key + ' unknown', describe(row))
            del row[key]
            self.assertIn(key + ' unknown', describe(row))

    def test_no_flags_still_requires_review(self):
        row = dict(runs()[1], covstep_successful=True, warning_messages=[])
        self.assertIn('review source and applicability', describe(row))
        self.assertIn('outside', describe(dict(row, reader='other')))

    def test_invalid_samples(self):
        for bad in (-1, None, True, float('inf'), float('nan')):
            for t, c in [(bad, 4), (1, bad)]:
                with self.assertRaises(ValueError):
                    auc([example[0], (t, c, 'mg/L')])
        for data in ([], example[:1]):
            with self.assertRaises(ValueError):
                auc(data)

    def test_first_hour_and_mixed_units(self):
        for method in ('linear', 'lin_up_log_down'):
            self.assertEqual(auc(example[:2], method), 2)
            mixed = [example[2], (1, 4000, 'ug/L'), example[0]]
            self.assertAlmostEqual(auc(mixed, method), auc(example, method))

    def test_input_corruption_needs_external_evidence(self):
        # These are consequences of bad input, never acceptable reference AUCs.
        missing = [example[0], example[2]]
        mislabeled = [example[0], (1, 4000, 'mg/L'), example[2]]
        self.assertEqual(auc(missing), 3)
        self.assertEqual(auc(mislabeled), 6002)
        self.assertNotEqual([p[0] for p in missing], [0, 1, 3])
        self.assertNotEqual(mislabeled[1], (1, 4000, 'ug/L'))
