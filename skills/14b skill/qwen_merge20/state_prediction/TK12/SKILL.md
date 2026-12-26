

# Valve Action Prediction Skill for Instance TK12

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) from the action input.
2. **Determine the comparison case** between the connected tanks:
   - **HIGH**: Left tank > Right tank (e.g., A > B for V1)
   - **EQUAL**: Left tank = Right tank (e.g., B = C for V2)
   - **LOW**: Left tank < Right tank (e.g., C < D for V3)
3. **Look up the change vector** in the conditional rules table for the valve and comparison case.
4. **Apply the delta vector** to all four tanks simultaneously:  
   `next_state[i] = max(0, before[i] + delta[i])`  
   Clamp negative values to zero.

---

## Conditional Rules Table

| Valve | Comparison Case | Delta Vector       | Supporting Evidence |
|-------|------------------|--------------------|---------------------|
| **V1 (A-B)** | **HIGH (A > B)** | `[-1, 0, +1, -1]` | H02, H03, H08, H11, H16 |
| **V1 (A-B)** | **EQUAL (A = B)** | `[-1, 0, 0, 0]` | H02, H08, H11, H16 |
| **V1 (A-B)** | **LOW (A < B)** | `[-1, 0, +1, 0]` | H01, H04, H06, H11, H16, H19, H20 |
| **V2 (B-C)** | **HIGH (B > C)** | `[+1, -1, 0, -1]` | H02, H03, H06, H10, H12, H18 |
| **V2 (B-C)** | **EQUAL (B = C)** | `[0, 0, +1, 0]` | H12 |
| **V2 (B-C)** | **LOW (B < C)** | `[0, 0, +1, -1]` | H01, H04, H08, H12, H14, H19, H20 |
| **V3 (C-D)** | **HIGH (C > D)** | `[0, +1, -1, 0]` | H01, H02, H03, H05, H08, H12, H13, H17, H18, H20 |
| **V3 (C-D)** | **EQUAL (C = D)** | `[0, 0, +1, 0]` | H01, H02, H12, H13, H17, H18 |
| **V3 (C-D)** | **LOW (C < D)** | `[+1, +1, -1, 0]` | H02, H06, H10, H12, H19, H20 |

---

## Unresolved Cases

- **H19 Step 4**: For V3 (C-D) in **HIGH** case, the observed result did not match the expected delta `[0, +1, -1, 0]` (no change occurred). This may indicate a data inconsistency or a boundary condition (e.g., D=3).
- **V2 (B-C) in EQUAL case**: Only confirmed by H12; no other sources explicitly validate this rule.
- **V1 (A-B) in EQUAL case**: Confirmed by H16, but earlier sources (e.g., H01) did not test this scenario.

---

## Notes

- **Clamping to Zero**: If any tank level becomes negative after applying the delta, set it to zero.
- **Conflict Resolution**: Conflicting deltas (e.g., H07 for V2-HIGH) are resolved by prioritizing rules supported by multiple consistent sources (e.g., H12).
- **Unobserved Cases**: No rules are provided for comparison cases not tested in the sources (e.g., V2-HIGH in H07). Apply the table only for the listed cases.

---

## Example

**Input:**  
- Before: `[5, 7, 7, 4]`  
- Action: `V1`  
- Comparison: A < B (LOW)  

**Steps:**  
1. Identify V1 (A-B).  
2. A < B → LOW case.  
3. Delta: `[-1, 0, +1, 0]`.  
4. Apply:  
   - A: `5 - 1 = 4`  
   - B: `7 + 0 = 7`  
   - C: `7 + 1 = 8`  
   - D: `4 + 0 = 4`  

**Output:** `[4, 7, 8, 4]` ✅ Matches H01's evidence.