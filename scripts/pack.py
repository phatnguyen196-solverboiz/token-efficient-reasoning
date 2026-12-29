"""Nén bảng JSON trước khi đưa vào ngữ cảnh. Dùng thư viện chuẩn."""
import json
import sys

def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'), allow_nan=False)

def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError('duplicate key')
    return obj

def pack(raw):
    # Giữ nguyên dữ liệu nếu có khóa trùng hoặc biểu diễn số thay đổi.
    try:
        data = json.loads(raw, object_pairs_hook=unique)
        compact = dump(data)
        compact.encode("utf8")
        if json.loads(raw, parse_float=str, parse_int=str) != json.loads(compact, parse_float=str, parse_int=str):
            return raw
        if not isinstance(data, list) or not data or not isinstance(data[0], dict):
            return compact
        keys = list(data[0])
        if any(not isinstance(row, dict) or list(row) != keys for row in data):
            return compact
        # Tách tên cột một lần, sau đó kiểm tra khôi phục toàn bộ bản ghi.
        table = dump(dict(columns=keys, rows=[list(row.values()) for row in data]))
        parsed = json.loads(table)
        restored = [dict(zip(parsed['columns'], row, strict=True)) for row in parsed['rows']]
        if dump(restored) == compact and len(table) < len(compact):
            return table
        return compact
    except (ValueError, OverflowError, RecursionError):
        return raw

if __name__ == '__main__':
    with open(sys.argv[1], encoding='utf8') as source:
        sys.stdout.write(pack(source.read()))
