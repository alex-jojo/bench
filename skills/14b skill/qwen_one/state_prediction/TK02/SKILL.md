

### Skill: Valve Action Rules for Water Level Changes

**Rules for Valve Actions:**

1. **Valve V1 (A-B):**
   - **HIGH (A > B):** `[-1, 0, -1, +1]`  
     - A decreases by 1, C decreases by 1, D increases by 1.
   - **EQUAL (A = B):** `[+1, 0, 0, -1]`  
     - A increases by 1, D decreases by 1.
   - **LOW (A < B):** `[+1, 0, 0, 0]`  
     - A increases by 1.

2. **Valve V2 (B-C):**
   - **HIGH (B > C):** `[-1, 0, 0, 0]`  
     - A decreases by 1.
   - **EQUAL (B = C):** `[0, 0, +1, -1]`  
     - C increases by 1, D decreases by 1.
   - **LOW (B < C):** `[-1, +1, 0, +1]`  
     - A decreases by 1, B increases by 1, D increases by 1.

3. **Valve V3 (C-D):**
   - **HIGH (C > D):** `[0, 0, +1, 0]`  
     - C increases by 1.
   - **EQUAL (C = D):** `[-1, -1, +1, 0]`  
     - A and B decrease by 1, C increases by 1.
   - **LOW (C < D):** `[-1, 0, -1, 0]`  
     - A decreases by 1, C decreases by 1.

**Observations and Resolutions:**
- **Consistent Patterns:** Rules for V2 and V3 are consistently supported by multiple trajectories (e.g., H01, H02, H06 for V2; H01, H04, H10 for V3).
- **V1 Inconsistencies:** Some V1 steps (e.g., H09 step 3, H08 step 4) show deltas that deviate from the proposed rules. These may reflect edge cases where tank levels are clamped to zero or data anomalies. However, the most frequent and supported deltas are used for V1.
- **Validation:** Rules align with trajectories like H01 (V2 LOW), H03 (V2 LOW), H05 (V2 HIGH), and H04 (V3 LOW).

**Unresolved Cases:**
- V1 HIGH/LOW deltas in some steps (e.g., H09 step 3) do not fully match the proposed rules, suggesting potential exceptions or data inconsistencies. Further analysis may refine these rules.