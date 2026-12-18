

# Valve Delta Rule Synthesis for Instance TK01

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its assigned tanks (A-B, B-C, C-D).
2. **Compare the before levels** of the valve's assigned tanks to determine the comparison_case:
   - **HIGH** if left > right
   - **EQUAL** if left == right
   - **LOW** if left < right
3. **Apply the delta vector** from the supported rules for the valve and comparison_case:
   - For tested cases, use the consistent delta vectors from multiple sources.
   - For untested cases, mark as unresolved.
4. **Simultaneously update all four tanks** using next_state[i] = max(0, before[i] + delta[i]).

## Supported Rules (Consistent Across Sources)
### **V1 (A & B)**
- **HIGH (A > B):** `[+1, 0, 0, 0]`  
  *Example:* A increases by 1, B unchanged (confirmed in H01, H02, H08, H18).
- **EQUAL (A == B):** `[0, +1, 0, 0]`  
  *Example:* B increases by 1, A unchanged (confirmed in H02, H03, H08).
- **LOW (A < B):** `[-1, 0, 0, 0]`  
  *Example:* A decreases by 1, B unchanged (confirmed in H02, H03, H08).

### **V2 (B & C)**
- **LOW (B < C):** `[0, -1, +1, 0]`  
  *Example:* B decreases by 1, C increases by 1 (confirmed in H02, H03, H08, H18).
- **EQUAL (B == C):** `[0, 0, +1, 0]`  
  *Example:* C increases by 1, B unchanged (confirmed in H02, H03, H08).
- **HIGH (B > C):** `[0, +1, -1, 0]`  
  *Example:* B increases by 1, C decreases by 1 (confirmed in H03, H08).

### **V3 (C & D)**
- **LOW (C < D):** `[0, 0, -1, +1]`  
  *Example:* C decreases by 1, D increases by 1 (confirmed in H01, H03, H08, H18).
- **EQUAL (C == D):** `[0, 0, 0, 0]`  
  *Example:* No change (inferred from absence of evidence in H02, H08).
- **HIGH (C > D):** `[0, 0, +1, 0]`  
  *Example:* C increases by 1, D unchanged (confirmed in H01, H03, H08).

## Unresolved Cases
- **V1 LOW (A < B):** No direct evidence (H02, H03, H08 show A unchanged in LOW cases).
- **V2 HIGH (B > C):** No direct evidence (H03, H08 show B unchanged in HIGH cases).
- **V3 EQUAL (C == D):** No direct evidence (H02, H08 infer no change).
- **V3 HIGH (C > D):** Conflicting evidence:
  - H01: `[0, 0, +1, 0]` (C increases)
  - H03: `[+1, 0, +1, 0]` (A and C increase)
  - H08: `[0, 0, +1, 0]` (C increases)
  - H13: `[+1, 0, +1, -1]` (A and C increase, D decreases)

## Key Constraints
- **Clamping:** All updates are clamped to `max(0, ...)`.
- **Simultaneous Updates:** All four tanks are updated with the same delta vector, even if the valve affects only two tanks.
- **Unobserved Interactions:** Non-connected tanks (e.g., V3 affecting A) are untested and may be errors or exceptions.

## Notes
- **H03's V3 HIGH case** includes a +1 change to A, which contradicts the valve's assignment to C and D. This may indicate a data error or an untested rule.
- **H05 and H13** suggest symmetry in delta vectors (e.g., V1 LOW = [-1, +1, 0, 0]), but these are inferred, not observed.
- **H04 and H13** show inconsistencies in Step 3 (unexplained A changes), which may indicate trajectory errors or untested rules.

## Example Calculation
**Before:** [8, 5, 10, 9]  
**Valve:** V1 (A > B)  
**Comparison Case:** HIGH  
**Delta:** [+1, 0, 0, 0]  
**After:** [9, 5, 10, 9] (A increases by 1, others unchanged)

**Before:** [9, 5, 10, 9]  
**Valve:** V2 (B < C)  
**Comparison Case:** LOW  
**Delta:** [0, -1, +1, 0]  
**After:** [9, 4, 11, 9] (B decreases by 1, C increases by 1)

**Before:** [9, 4, 11, 9]  
**Valve:** V3 (C > D)  
**Comparison Case:** HIGH  
**Delta:** [0, 0, +1, 0]  
**After:** [9, 4, 12, 9] (C increases by 1, D unchanged)