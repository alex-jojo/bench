

```markdown
# Water Valve Control Skill

## Supported Rules

**Valve V1 (A and B):**
- **HIGH (A > B):** A increases by 1, B stays the same.
- **EQUAL (A == B):** A increases by 1, B increases by 1.
- **LOW (A < B):** A increases by 1, B decreases by 1.

**Valve V2 (B and C):**
- **HIGH (B > C):** B decreases by 1, C increases by 1.
- **EQUAL (B == C):** B decreases by 1, C decreases by 1.
- **LOW (B < C):** B increases by 1, C decreases by 1.

**Valve V3 (C and D):**
- **HIGH (C > D):** C decreases by 1, D stays the same.
- **EQUAL (C == D):** C decreases by 1, D stays the same.
- **LOW (C < D):** D decreases by 1, C stays the same.

## Applicability
- **Valve V1:** Applies when A and B are compared. Adjusts A and B based on their relative levels.
- **Valve V2:** Applies when B and C are compared. Adjusts B and C based on their relative levels.
- **Valve V3:** Applies when C and D are compared. Adjusts C and D based on their relative levels.

## Unresolved Cases
- **Inconsistent Data:** Trajectory H01 (V2 opening) shows unexpected behavior where C decreases but B remains unchanged despite equal levels. This may indicate data anomalies or unaccounted rules.
- **Edge Cases:** When levels are zero, changes are capped at zero. For example, if C is 0 and D is 0 (EQUAL), C would decrease to -1 but is set to 0.

## Cited Observations
- **H01:** V2 opened on equal B and C, but C decreased while B stayed. Suggests potential rule variation or data error.
- **H05:** V2 opened on B < C, B decreased and C increased, aligning with the rule.
- **H02:** V3 opened on C > D, C decreased while D stayed, consistent with the rule.
```