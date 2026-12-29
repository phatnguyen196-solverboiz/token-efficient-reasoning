# Token-Efficient Reasoning (TER)

A compact agent skill for checking evidence, reusing verified results and reducing repetitive tool output. This repository contains **v1** and a standalone Python helper for JSON records.

## Use as a skill

Clone this repository into your personal Codex skills directory under the name `token-efficient-reasoning`. If that directory already exists, choose a separate location to inspect this version first.

```sh
git clone https://github.com/phatnguyen196-solverboiz/token-efficient-reasoning.git ~/.codex/skills/token-efficient-reasoning
```

In a new session, try this prompt.

> Use $token-efficient-reasoning to investigate the failing tests. Show the smallest reproducible case, what changed and how you verified it.

The workflow is in [SKILL.md](SKILL.md). The JSON helper is optional.

## Run the helper

Python 3.10 or newer. No external dependencies.

```sh
python3 scripts/pack.py records.json
python3 -m unittest discover -s tests -v
```

The helper reads one UTF-8 JSON file and writes to standard output. For example, these records share the same ordered fields.

```json
[{"sensor_id":1,"temperature_c":21},{"sensor_id":2,"temperature_c":23},{"sensor_id":3,"temperature_c":24}]
```

The output stores the field names once.

```json
{"columns":["sensor_id","temperature_c"],"rows":[[1,21],[2,23],[3,24]]}
```

Recover a record by pairing each value with the column at the same index. For an input array, an output array means the records stayed in their original structure.

## Limits

- The helper compares character counts. Token savings depend on the tokenizer and the data.
- It loads the file into memory. Keep the original for exact formatting, numeric spelling or signed data.
- Simple requests may cost more when skill instructions are loaded. This skill cannot measure account quota or control a model's internal reasoning budget.
