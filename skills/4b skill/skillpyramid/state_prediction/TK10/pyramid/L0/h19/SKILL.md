---
name: state-prediction-tk10-h19
description: |
  Skill: Valve Rule Inference from Trajectory H19
---

```markdown
### Skill: Valve Rule Inference from Trajectory H19

**Supported Rules:**
- **V1 (A/B):** When comparison is **HIGH** (A > B), delta = `[+1, 0, -1, +1]`.
- **V2 (B/C):** When comparison is **LOW** (B < C), delta = `[0, 0, 0, +1]`.
- **V3 (C/D):** When comparison is **HIGH** (C > D), delta = `[0, 0, -1, 0]`.

**Applicability:**
- These rules align with the observed changes in trajectory H19. For example:
  - **V3** in step 1 (C=8 > D=5 → HIGH) reduced C by 1 and left D unchanged.
  - **V1** in step 2 (A=6 > B=3 → HIGH) increased A by 1, decreased C by 1, and increased D by 1.
  - **V2** in step 3 (B=3 < C=6 → LOW) increased D by 1.

**Unresolved Cases:**
- **V1** in other comparison cases (EQUAL, LOW) are untested. For example, if A = B (EQUAL), the delta could be `[0, 0, 0, 0]` or another pattern.
- **V2** in HIGH (B > C) or EQUAL comparisons are untested. The rule for LOW is inferred from the single step, but others are not confirmed.
- **V3** in EQUAL or LOW comparisons are untested. The rule for HIGH is confirmed, but others are unknown.

**Evidence-Based Constraints:**
- The rules for V1, V2, and V3 are derived from the specific comparison cases in H19. Other cases are not covered by the trajectory and must be inferred or tested separately.
- The delta for V1 in HIGH cases affects all tanks, which contradicts the problem's initial assumption of tank-specific effects. This inconsistency suggests potential errors in the trajectory or the problem's setup.

**Conclusion:**
The trajectory H19 provides partial rules for valve behavior. The derived rules are supported by the observed steps, but untested cases (e.g., V1 in EQUAL/LOW, V2 in HIGH/EQUAL, V3 in EQUAL/LOW) require further validation. The current rules are sufficient for the given instance but may not generalize to all scenarios.
```
