import json
import unittest

from scripts.pack import pack


class PackTests(unittest.TestCase):
    def test_round_trip(self):
        records = [{"sensor_id": i, "temperature_c": i + 20} for i in range(8)]
        table = json.loads(pack(json.dumps(records)))
        restored = [dict(zip(table["columns"], row, strict=True)) for row in table["rows"]]
        self.assertEqual(restored, records)

    def test_small_or_mixed_rows(self):
        for rows in ([], [{"x": 1}], [{"a": None}, {"b": 2}],
                     [{"a": 1, "b": 2}, {"b": 2, "a": 1}]):
            self.assertEqual(json.loads(pack(json.dumps(rows))), rows)

    def test_original_text_fallback(self):
        for raw in ('{"a":1,"a":2}', '[-0]', '[1e-3]', 'invalid'):
            self.assertEqual(pack(raw), raw)

    def test_unicode_and_nested_values(self):
        rows = [{"city_name": "Hà Nội", "values": [False, None, {"x": i}]} for i in range(9)]
        obj = json.loads(pack(json.dumps(rows)))
        self.assertEqual(obj["rows"], [list(row.values()) for row in rows])
