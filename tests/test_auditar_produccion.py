"""Tests del auditor; no son ejecuciones de los 17 subagentes."""
import copy
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
spec = importlib.util.spec_from_file_location('auditor', ROOT / 'scripts/auditar_produccion.py')
a = importlib.util.module_from_spec(spec)
spec.loader.exec_module(a)

class AuditTests(unittest.TestCase):
    def setUp(self):
        self.data = a.load_snapshot(a.DEFAULT)

    def codes(self, data=None):
        return {i['code'] for i in a.audit(data or self.data)['issues']}

    def test_baseline_counts(self):
        c = a.audit(self.data)['counts']
        self.assertEqual((c['references'], c['video_shots'], c['clips']), (64, 68, 53))
        self.assertEqual((c['video_montage_s'], c['nominal_generated_s']), (170, 240))

    def test_pilot_counts(self):
        c = a.audit(self.data)['counts']
        self.assertEqual((c['pilot_shots'], c['pilot_seconds'], c['pilot_references']), (10, 32, 10))

    def test_snapshot_is_not_pixel_verification(self):
        self.assertEqual(a.audit(self.data)['evidence_mode'], 'snapshot_metadata')

    def test_real_c02_overflow(self):
        hits = [i['target'] for i in a.audit(self.data)['issues'] if i['code'] == 'OUT_OF_RANGE']
        self.assertEqual(hits, ['C02/BA-P5/alternative_s'])

    def test_real_c28_handle(self):
        hits = [i['target'] for i in a.audit(self.data)['issues'] if i['code'] == 'TAIL_HANDLE']
        self.assertEqual(hits, ['C28/BF-P6/ideal_s'])

    def test_event_anchors_not_invented(self):
        self.assertEqual(sum(i['code'] == 'EVENT_ANCHOR' for i in a.audit(self.data)['issues']), 8)

    def test_insert_at_24fps_valid(self):
        self.assertNotIn('MONTAGE_DURATION', self.codes())

    def test_wrong_fps_detected(self):
        self.data['fps'] = 30
        self.assertIn('MONTAGE_DURATION', self.codes())

    def test_missing_pilot_reference(self):
        del self.data['references']['REF-01']
        self.assertTrue({'REF_SET', 'PILOT_REFERENCE_MISSING'} <= self.codes())

    def test_sha_malformed(self):
        self.data['references']['REF-01']['git_blob_sha'] = 'inventado'
        self.assertIn('REF_SHA', self.codes())

    def test_wrong_file_id(self):
        self.data['references']['REF-01']['path'] = self.data['references']['REF-02']['path']
        self.assertTrue({'REF_PATH_ID', 'REF_PATH_DUPLICATE'} <= self.codes())

    def test_duplicate_budget_row(self):
        self.data['budget'].append(copy.deepcopy(self.data['budget'][0]))
        self.assertTrue({'SHOT_DUPLICATE', 'COUNT_MISMATCH'} <= self.codes())

    def test_missing_video_in_prompts(self):
        self.data['video_shot_ids_in_prompts'].pop()
        self.assertIn('VIDEO_SET', self.codes())

    def test_duplicate_video_in_prompts(self):
        self.data['video_shot_ids_in_prompts'].append('BL-P5')
        self.assertIn('VIDEO_SET', self.codes())

    def test_shared_clip_conflict(self):
        self.data['budget'][1]['ideal_s'] = 9
        self.assertIn('CLIP_DURATION_CONFLICT', self.codes())

    def test_overlap(self):
        self.data['budget'][2]['in_s'] = 2
        self.assertIn('CLIP_OVERLAP', self.codes())

    def test_missing_checkout(self):
        with tempfile.TemporaryDirectory() as d:
            r = a.audit(self.data, Path(d))
            self.assertEqual(r['evidence_mode'], 'checkout_inconsistent')
            self.assertEqual(sum(i['code'] == 'CHECKOUT_MISSING' for i in r['issues']), 69)

    def test_changed_source_detected(self):
        with tempfile.TemporaryDirectory() as d:
            path = Path(d) / next(iter(self.data['source_blobs']))
            path.parent.mkdir(parents=True)
            path.write_text('changed')
            self.assertIn('CHECKOUT_STALE', {i['code'] for i in a.audit(self.data, Path(d))['issues']})

    def test_parent_path_rejected(self):
        with self.assertRaises(ValueError):
            a.safe_path(ROOT, '../outside')

    def test_absolute_path_rejected(self):
        with self.assertRaises(ValueError):
            a.safe_path(ROOT, '/etc/passwd')

    def test_gate_does_not_grant_permission(self):
        self.data['gates']['G2'] = 'aprobada'
        r = a.audit(self.data)
        self.assertTrue(r['g2_recorded_approved'])
        self.assertFalse(r['video_generation_authorized'])

    def test_g2_pending(self):
        self.assertFalse(a.audit(self.data)['g2_recorded_approved'])

    def test_c02_candidate_eight_seconds(self):
        for row in self.data['budget']:
            if row['clip'] == 'C02':
                row['alternative_s'] = 8
        self.assertNotIn('OUT_OF_RANGE', self.codes())

    def test_c28_candidate_ten_seconds(self):
        for row in self.data['budget']:
            if row['clip'] == 'C28':
                row['ideal_s'] = 10
        self.assertNotIn('TAIL_HANDLE', self.codes())

    def test_unsupported_schema(self):
        self.data['schema_version'] = 2
        with self.assertRaises(ValueError):
            a.audit(self.data)

    def test_empty_input_not_success(self):
        self.data['budget'] = []
        with self.assertRaises(ValueError):
            a.audit(self.data)

    def test_zero_fps_rejected(self):
        self.data['fps'] = 0
        with self.assertRaises(ValueError):
            a.audit(self.data)

    def test_partial_interval_rejected(self):
        self.data['budget'][0]['out_s'] = None
        with self.assertRaises(ValueError):
            a.audit(self.data)

    def test_negative_duration_rejected(self):
        self.data['budget'][0]['montage_s'] = -1
        with self.assertRaises(ValueError):
            a.audit(self.data)

    def test_duplicate_json_key_rejected(self):
        with self.assertRaises(ValueError):
            json.loads('{"a":1,"a":2}', object_pairs_hook=a.unique_object)

    def test_git_blob_sha(self):
        with tempfile.TemporaryDirectory() as d:
            p = Path(d) / 'x'
            p.write_bytes(b'hello\n')
            self.assertEqual(a.git_blob_sha(p), hashlib.sha1(b'blob 6\0hello\n').hexdigest())

    def test_baseline_not_approved(self):
        self.assertTrue(a.audit(self.data)['has_blocking_findings'])
        self.assertIn('APPROVAL_CONFLICT', self.codes())

if __name__ == '__main__':
    unittest.main()
