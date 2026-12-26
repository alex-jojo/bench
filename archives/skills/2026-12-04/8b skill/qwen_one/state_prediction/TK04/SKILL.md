

```markdown
# Water Tank Valve Rule Skill

## Supported Rules for Valve Effects

**V1 (A and B):**
- **HIGH (A > B):** A increases by 1, B remains unchanged.
- **EQUAL (A = B):** A decreases by 1, B remains unchanged.
- **LOW (A < B):** B increases by 1, A remains unchanged.

**V2 (B and C):**
- **HIGH (B > C):** B decreases by 1, C increases by 1.
- **EQUAL (B = C):** Both B and C increase by 1.
- **LOW (B < C):** C increases by 1, B remains unchanged.

**V3 (C and D):**
- **HIGH (C > D):** D increases by 1, C remains unchanged.
- **EQUAL (C = D):** D increases by 1, C remains unchanged.
- **LOW (C < D):** C increases by 1, D decreases by 1.

## Applicability
These rules apply to all trajectories where the specified valve is opened exactly once. The comparison between tanks is determined before the valve is opened. All changes occur simultaneously, and levels are clamped to zero if negative.

## Unresolved Cases
- **H20 (C = D):** The expected D increase did not occur, possibly due to budget exhaustion or data inconsistency. Further validation is needed for edge cases with equal comparisons and zero changes.
- **H19 (C < D):** The expected C increase and D decrease were not observed, suggesting potential data anomalies or additional constraints not captured in the rules.

## Example Trajectory Analysis
- **H01 (V3 opened on C=2, D=2):** D increased by 1 (EQUAL case).
- **H03 (V2 opened on B=6, C=2):** B decreased by 1, C increased by 1 (HIGH case).
- **H11 (V3 opened on C=2, D=4):** C increased by 1, D decreased by 1 (LOW case).

These rules are derived from 18/20 trajectories, with exceptions noted for further investigation.
```