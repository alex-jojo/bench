# Contract hotel selection skill

Use the first matching rule:

1. `a AND d` → **Songting Hotel**
2. `b AND f` → **Yunbo Hotel**
3. `c AND e` → **Hechuan Hotel**
4. Otherwise → **Qinglan Hotel**

**Evidence and priority checks**
- **Hechuan:** H04 confirms it. Turning off `e` gives Qinglan (H05); turning off `c` rules out Hechuan (H07). H20 confirms Hechuan even with late arrival when `a` is false.
- **Yunbo:** H12 and H16 differ only in `b`, switching from Qinglan to Yunbo. H06 rules out putting Hechuan ahead of Yunbo when both match.
- **Songting:** Its branch is inferred, not directly confirmed. H10 rules out putting Yunbo first when both match; H08 rules out putting Hechuan first when both match.

**Unresolved alternatives:** None. This is the only allowed rule list consistent with all 20 records.