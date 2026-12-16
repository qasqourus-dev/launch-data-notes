"""Launch data notes No. 1: recompute every figure in the note from the two files in data/.

    pip install pandas
    python code/no1_reproduce.py

data/no1_launches.csv.gz              one row per launch created 12 Dec 14:24 to 14 Dec 22:21 UTC whose creation slot
                                      and the 5 slots after it are fully recorded: mint, creation slot, day, mode
data/no1_outside_buys_by_slot.csv.gz  for each launch and slot offset (0 = creation slot, up to 5) with at least one
                                      outside buy: buys, SOL, buys that paid the block-0 fee and the fee in SOL,
                                      distinct wallets, and SOL / wallets from repeat and one-launch wallets

"Outside" = any buyer that is neither the create event's creator nor its signer.
"Repeat" wallets bought in the first 5 slots of 20+ launches in the window (any mode); "one-launch" wallets in exactly 1.
Any launch can be checked on a block explorer by its mint.
"""
import pandas as pd

L = pd.read_csv("data/no1_launches.csv.gz")
B = pd.read_csv("data/no1_outside_buys_by_slot.csv.gz").merge(L[["mint", "mode"]], on="mint")

def share(launches, k):
    return 100 * launches.mint.isin(B[B.slot_offset == k].mint).mean()

print(f"Launches: {len(L):,}  ({(L['mode'] == 'mayhem').mean():.1%} Mayhem)")
for name, sub in [("all", L), ("standard", L[L["mode"] == "standard"]), ("mayhem", L[L["mode"] == "mayhem"])]:
    print(f"{name:9s} n={len(sub):6,}  outside buy share by slot 0..5: "
          + "  ".join(f"{share(sub, k):4.1f}%" for k in range(6)))
print("\nBy day, slot 0 (all / standard), slot 1 (standard / mayhem):")
for d, x in L.groupby("day"):
    s, m = x[x["mode"] == "standard"], x[x["mode"] == "mayhem"]
    print(f"  {d}  n={len(x):,}  {share(x, 0):.1f}% / {share(s, 0):.1f}%   {share(s, 1):.1f}% / {share(m, 1):.1f}%")

b0, b1 = B[B.slot_offset == 0], B[B.slot_offset == 1]
sq = b0[b0["mode"] != "other"]  # SOL-quoted launches; "other" launches are quoted in another token (SOL amount 0)
paid = sq[sq.fee_buys == sq.buys]
print(f"\nSOL-quoted outside block-0 buys paying the block-0 fee: {sq.fee_buys.sum():,} of {sq.buys.sum():,}"
      f" ({sq.fee_buys.sum() / sq.buys.sum():.2%}); fee / SOL where every buy paid: {paid.block0_fee.sum() / paid.sol.sum():.3%}")
st = b0[b0["mode"] == "standard"]
print(f"  standard launches only: {st.fee_buys.sum():,} of {st.buys.sum():,} ({st.fee_buys.sum() / st.buys.sum():.2%})")
print(f"Other-quote outside block-0 buys with a block-0 fee (rate not checked): "
      f"{b0[b0['mode'] == 'other'].fee_buys.sum():,} of {b0[b0['mode'] == 'other'].buys.sum():,}")
print(f"Slot-1 buys paying it: {b1.fee_buys.sum()}")

S = B[B["mode"] == "standard"]
print("\nStandard launches                  slot0      slot1      slot2")
rows = {
    "outside SOL":                       lambda x: f"{x.sol.sum():,.0f}",
    "median SOL per launch, when any":   lambda x: f"{x.sol.median():.2f}",
    "SOL from repeat wallets":           lambda x: f"{x.sol_repeat.sum() / x.sol.sum():.0%}",
    "SOL from one-launch wallets":       lambda x: f"{x.sol_one.sum() / x.sol.sum():.0%}",
    "launches w/ 2+ one-launch wallets": lambda x: f"{(x.wallets_one >= 2).sum():,}",
}
for label, f in rows.items():
    print(f"{label:34s}" + "".join(f"{f(S[S.slot_offset == k]):>11s}" for k in range(3)))
