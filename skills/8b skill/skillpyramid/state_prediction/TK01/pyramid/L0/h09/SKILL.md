---
name: state-prediction-tk01-h09
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Delta = `[0, +1, 0, 0]`  
    *Example:* Step 2: `[7,7,5,6]` → `[7,8,5,6]` (B increases by 1).
  - **LOW (A < B):** Delta = `[-1, +1, 0, 0]`  
    *Example:* Step 3: `[7,8,5,6]` → `[6,9,4,6]` (A decreases by 1, B increases by 1).
  - **HIGH (A > B):** *Unresolved* (no observed cases).

- **V2 (B-C):**
  - **HIGH (B > C):** Delta = `[0, +1, 0, +1]`  
    *Example:* Step 4: `[6,9,4,6]` → `[6,10,4,7]` (B increases by 1, D increases by 1).
  - **EQUAL (B = C):** *Unresolved* (no observed cases).
  - **LOW (B < C):** *Unresolved* (no observed cases).

- **V3 (C-D):**
  - **EQUAL (C = D):** Delta = `[0, 0, 0, +1]`  
    *Example:* Step 1: `[7,7,5,5]` → `[7,7,5,6]` (D increases by 1).
  - **LOW (C < D):** Delta = `[0, 0, 0, +1]`  
    *Example:* Step 5: `[5,10,3,8]` → `[5,10,3,9]` (D increases by 1).
  - **HIGH (C > D):** *Unresolved* (no observed cases).

**Observations:**
- **V3** consistently increases D by 1 regardless of comparison case (EQUAL or LOW). This suggests the delta for V3 is fixed at `[0, 0, 0, +1]` for all cases.
- **V2** in HIGH cases increases B and D by 1, but no evidence for other comparison cases.
- **V1** in EQUAL and LOW cases modifies A and B predictably, but no data for HIGH.

**Unresolved Cases:**
- **V1's HIGH** (A > B) and **V2's EQUAL/LOW** and **V3's HIGH** remain untested. Future trajectories may reveal these rules.
