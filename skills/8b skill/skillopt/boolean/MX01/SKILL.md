

Ordered decisions:
1. If (e AND f), then P0
2. If (a AND b), then P1
3. If (c AND d), then P2
Default: P3

## Dependencies
- P0 requires executive sender (e) and urgent request (f)
- P1 requires service failure (a) and customer impact (b)
- P2 requires no workaround (c) and deadline (d)
- P3 is default when none of the above apply

Ordered decisions: (f OR e) → P0, (b AND c) → P1, (a AND d) → P2, default → P3

Selection: P0 if (f OR e), P1 if (b AND c), P2 if (a AND d), else P3
