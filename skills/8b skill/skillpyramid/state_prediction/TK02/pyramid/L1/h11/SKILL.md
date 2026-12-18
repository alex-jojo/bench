---
name: state-prediction-tk02-h11
description: |
  Skill: Valve Delta Rules for Comparison Cases with Reuse
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
1. **Valve V3:**
   - **EQUAL (C = D):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 EQUAL | provides: delta [-1, -1, +1, 0]]  
     *Example:* Initial `[4,4,10,10]` → After `[3,3,11,10]` (C increases by 1, A/B decrease by 1).

2. **Valve V1:**
   - **EQUAL (A = B):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 EQUAL | provides: delta [+1, 0, 0, -1]]  
     *Example:* Initial `[3,3,12,10]` → After `[4,3,12,9]` (A increases by 1, D decreases by 1).

3. **Valve V2:**
   - **LOW (B < C):** [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: delta [0, +1, 0, +1]]  
     *Example:* Initial `[4,3,12,9]` → After `[3,4,12,10]` (B increases by 1, D increases by 1).

**Unresolved Cases:**
- **Valve V3 LOW (C < D):** No evidence provided to determine the delta vector.
- **Valve V1 HIGH (A > B) and LOW (A < B):** No observed examples.
- **Valve V2 EQUAL (B = C) and HIGH (B > C):** No observed examples.

**Observations:**
- The trajectory confirms that deltas are applied to all four tanks simultaneously, regardless of the valve's direct connection. This suggests the rules are predefined and not tied to the valve's physical connections.
- The reward of 0 indicates the budget was exhausted, but individual steps (e.g., V3's HIGH case) were correctly executed based on the rules.

**Note:** This skill is derived from the given trajectory and does not generalize to untested cases.
