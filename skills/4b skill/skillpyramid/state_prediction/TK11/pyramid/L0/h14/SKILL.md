---
name: state-prediction-tk11-h14
description: |
  Skill: Valve Effects Inferred from Trajectory
---

```markdown
### Skill: Valve Effects Inferred from Trajectory

**Rules Supported:**
- **V1 (A, B):** When opened, the change depends on the comparison between A and B:
  - **HIGH (A > B):** B increases by 1, A remains unchanged.
  - **LOW (A < B):** B decreases by 1, A remains unchanged.
  - **EQUAL (A = B):** B remains unchanged, A remains unchanged.
- **V2 (B, C):** When opened, the change depends on the comparison between B and C:
  - **HIGH (B > C):** B and C remain unchanged.
  - **LOW (B < C):** B decreases by 1, C remains unchanged.
  - **EQUAL (B = C):** B decreases by 1, C remains unchanged.
- **V3 (C, D):** No data to infer effects.

**Unresolved Cases:**
- **V2's effect on D:** In trajectory H14, V2 opens and D changes (e.g., from 8 → 9, 9 → 10, 10 → 9). This contradicts the valve assignment (V2 affects only B and C). The evidence rules out V2 affecting D, but the data shows D changes, suggesting an untested possibility that V2 also affects D under certain conditions.

**Trajectory Evidence:**
- **H14 Step 1:** V2 opens (B=4, C=4 → EQUAL). B decreases by 1 (3), C remains 4. D increases by 1 (8 → 9). This contradicts the valve assignment but is observed.
- **H14 Step 2:** V2 opens (B=3, C=4 → LOW). B decreases by 1 (2), C remains 4. D increases by 1 (9 → 10).
- **H14 Step 6:** V2 opens (B=5, C=4 → HIGH). B and C remain unchanged. D decreases by 1 (10 → 9).

**Conclusion:**
The rules for V1 and V2 are supported by the trajectory, but V2's effect on D remains untested. The data suggests a possible inconsistency in the valve assignments or an unaccounted external factor affecting D when V2 is opened.
```
