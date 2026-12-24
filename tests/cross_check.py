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
    "order_filled_v2": (
        "f()(uint8,uint256,uint256,uint256,uint256,bytes32,bytes32)",
        ["side", "token_id", "maker_amount_filled", "taker_amount_filled", "fee", "builder", "metadata"],
    ),
}
INDEXED = {"transfer": ["from_address", "to_address"], "uniswap_v3_swap": ["sender", "recipient"], "order_filled_v2": ["maker", "taker"]}

source = pathlib.Path(__file__).with_name("real_vectors_tests.blood").read_text()
rows = fields = bad = 0
for block in source.split('\ntest "')[1:]:
    kind, topics, data = re.search(
        r'decode_(\w+)\(log_of\("0x\w+", \[([^\]]*)\], "(0x\w*)"\)', block
    ).groups()
    sig, names = SIGS[kind]
    out = subprocess.check_output(["cast", "decode-abi", "--json", sig, data])
    values = json.loads(out, parse_int=str)
    if isinstance(values, dict):  # older cast wraps the list
        values = values["data"]
    want = dict(zip(names, (str(v) for v in values)))
    for name, topic in zip(INDEXED[kind], re.findall(r'"0x(\w{64})"', topics)[1:]):
        want[name] = "0x" + topic[-40:]
    if kind == "order_filled_v2":
        # order_hash is the whole first topic; the addresses follow it.
        words = re.findall(r'"(0x\w{64})"', topics)
        want = {k: v for k, v in want.items() if k not in INDEXED[kind]}
        want.update(order_hash=words[1], maker="0x" + words[2][-40:], taker="0x" + words[3][-40:])
    got = dict(re.findall(r'got\.(\w+)(?:\.\w+\(\))? == "?([^"\n]+)"?', block))
    rows += 1
    fields += len(want)
    for name, value in want.items():
        if got.get(name) != value:
            bad += 1
            print(f"mismatch in {block.splitlines()[0]} {name}: {got.get(name)} != {value}")
print(f"rows={rows} fields={fields} mismatches={bad}")
sys.exit(1 if bad or not rows else 0)
