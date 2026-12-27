

```markdown
# Valve Delta Rules for Instance TK04

## Application Procedure

1. **Identify the specified valve (V1, V2, V3).**
2. **Determine the comparison case (HIGH, EQUAL, LOW) based on the before state:**
   - **V1 (A/B):** Compare A and B.
   - **V2 (B/C):** Compare B and C.
   - **V3 (C/D):** Compare C and D.
3. **Apply the delta vector for the identified valve and comparison case.**
4. **Update each tank's level:**
   - `new_level[i] = max(0, before[i] + delta[i])`
   - Where `i` is 0 (A), 1 (B), 2 (C), 3 (D).

---

## Conditional Rules

### **V1 (A/B)**
- **HIGH (A > B):**
  - **Deltas:** `[0,0,0,0]`, `[1,0,-1,1]`, `[1,0,0,0]`, `[1,0,-1,1]`, `[1,0,0,0]` (conflicting).
  - **Note:** No consensus. This case remains unresolved.
- **EQUAL (A = B):**
  - **Deltas:** `[-1,0,0,0]`, `[0,0,0,0]` (conflicting).
  - **Note:** No consensus. This case remains unresolved.
- **LOW (A < B):**
  - **Delta:** `[0, +1, 0, 0]` (confirmed by H02, H09, H10, H13, H14, H19, H20).

### **V2 (B/C)**
- **HIGH (B > C):**
  - **Deltas:** `[1,-1,1,0]`, `[-1,1,0,0]`, `[-1,1,+1,0]`, `[1,-1,+1,0]`, `[0,-1,+1,0]` (conflicting).
  - **Note:** No consensus. This case remains unresolved.
- **EQUAL (B = C):**
  - **Delta:** `[0, +1, +1, 0]` (confirmed by H02, H04, H07, H09, H10, H18, H19).
- **LOW (B < C):**
  - **Delta:** `[0, 0, 0, 1]` (confirmed by H01, H05, H06, H08, H14, H19, H20).

### **V3 (C/D)**
- **HIGH (C > D):**
  - **Deltas:** `[0,0,0,1]`, `[0,0,0,0]` (conflicting).
  - **Note:** No consensus. This case remains unresolved.
- **EQUAL (C = D):**
  - **Deltas:** `[0,0,0,1]`, `[0,0,0,0]` (conflicting).
  - **Note:** No consensus. This case remains unresolved.
- **LOW (C < D):**
  - **Delta:** `[0,0,1,-1]` (confirmed by H03, H04, H06, H08, H11, H14, H15, H18, H19).

---

## Unresolved Cases

- **V1 HIGH (A > B):** Conflicting deltas. No consensus.
- **V1 EQUAL (A = B):** Conflicting deltas. No consensus.
- **V2 HIGH (B > C):** Conflicting deltas. No consensus.
- **V3 HIGH (C > D):** Conflicting deltas. No consensus.
- **V3 EQUAL (C = D):** Conflicting deltas. No consensus.

---

## Notes

- **Delta Application:** All deltas apply to all four tanks, even though valves are assigned to two. This is inferred from trajectory data.
- **Data Inconsistencies:** Some rules (e.g., V2 LOW, V3 LOW) affect non-assigned tanks, suggesting potential errors in the trajectory or untested scenarios.
- **Unverified Cases:** For unresolved cases, apply the most supported delta vector based on majority sources, but note the conflicts.
```