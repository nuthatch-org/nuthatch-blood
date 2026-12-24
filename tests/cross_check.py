"""Re-decode every real-log vector with foundry `cast` and compare with the asserted values."""
import json
import pathlib
import re
import subprocess
import sys

SIGS = {
    "transfer": ("f()(uint256)", ["value"]),
    "uniswap_v3_swap": (
        "f()(int256,int256,uint160,uint128,int24)",
        ["amount0", "amount1", "sqrt_price_x96", "liquidity", "tick"],
    ),
}
INDEXED = {"transfer": ["from_address", "to_address"], "uniswap_v3_swap": ["sender", "recipient"]}

source = pathlib.Path(__file__).with_name("real_vectors_tests.blood").read_text()
rows = fields = bad = 0
for block in source.split('\ntest "')[1:]:
    kind, topics, data = re.search(
        r'decode_(\w+)\(log_of\("0x\w+", \[([^\]]*)\], "(0x\w*)"\)', block
    ).groups()
    sig, names = SIGS[kind]
    out = subprocess.check_output(["cast", "decode-abi", "--json", sig, data])
    want = dict(zip(names, (str(v) for v in json.loads(out, parse_int=str)["data"])))
    for name, topic in zip(INDEXED[kind], re.findall(r'"0x(\w{64})"', topics)[1:]):
        want[name] = "0x" + topic[-40:]
    got = dict(re.findall(r'got\.(\w+)(?:\.\w+\(\))? == "?([^"\n]+)"?', block))
    rows += 1
    fields += len(want)
    for name, value in want.items():
        if got.get(name) != value:
            bad += 1
            print(f"mismatch in {block.splitlines()[0]} {name}: {got.get(name)} != {value}")
print(f"rows={rows} fields={fields} mismatches={bad}")
sys.exit(1 if bad or not rows else 0)
