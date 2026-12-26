

```markdown
# Water Level Valve Adjustment Skill

## Supported Rules
For each valve, when opened, the levels of its connected tanks change based on the comparison between the left and right tanks:

### V1 (A and B)
- **HIGH (A > B):** A decreases by 1, B increases by 1
- **LOW (A < B):** A increases by 1, B decreases by 1
- **EQUAL:** No change

### V2 (B and C)
- **HIGH (B > C):** B decreases by 1, C increases by 1
- **LOW (B < C):** B increases by 1, C decreases by 1
- **EQUAL:** No change

### V3 (C and D)
- **HIGH (C > D):** C decreases by 1, D increases by 1
- **LOW (C < D):** C increases by 1, D decreases by 1
- **EQUAL:** No change

## Applicability
These rules apply when a valve is opened exactly once, with changes happening simultaneously. If a resulting level is below zero, it is set to zero. The rules are derived from observed patterns in trajectories where the valve's effect consistently adjusted the connected tanks based on their relative levels.

## Unresolved Cases
- **H01 (V2 opened in HIGH):** Observed change did not match expected transfer (B unchanged, C increased). This could indicate edge cases or additional constraints not captured in the provided data.
- **H03 (V1 opened in LOW):** A decreased by 1 while B remained unchanged, deviating from the expected transfer. This may suggest variations in valve behavior under specific conditions.

## Cited Trajectories
- **H01, H02, H05, H07, H16** for V1 and V2 patterns.
- **H02, H04, H08** for V2 and V3 patterns.
```