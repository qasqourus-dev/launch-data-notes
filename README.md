# Launch data notes

Short, dated measurements of Pump.fun token launches on Solana, by qasqourus. Each note makes one checkable claim, states what the data cannot show, and ships the data and code to recompute every figure.

| No. | Date | Note | Claim |
| --- | --- | --- | --- |
| 1 | 14 Dec 2026 | [Block-zero buying after Pump.fun's fee](notes/no1.html) | Pump.fun's post-fee 19.2% reproduces (18.0%), but it averages standard launches (41.2%) and Mayhem-mode launches (1.2%) |

## Recompute a note

```bash
pip install pandas
python code/no1_reproduce.py
```

## Data

Recorded from public Solana RPC log subscriptions to the Pump.fun bonding-curve program
(`6EF8rrecthR5Dkzon8Nwu78hRvfCKubJ14M5uBEwF6P`) and decoded with the event layouts in Pump.fun's published IDLs.
Gaps in the live feed were refetched from the chain; launches whose early slots could not be fully recorded are left out.
Each note's page lists its window, exclusions and limits.

These are measurements only, not advice to buy, sell or launch anything. Corrections are welcome as issues.

## Licence

Code: MIT. Notes and data: CC BY 4.0.
