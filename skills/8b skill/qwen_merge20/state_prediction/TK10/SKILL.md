

# Skill: Valve Delta Rules for Tank Level Changes (TK10)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) and its assigned tanks (A-B, B-C, C-D).
2. **Compare the assigned tanks** to determine the comparison case:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank == Right tank
   - **LOW**: Left tank < Right tank
3. **Retrieve the delta vector** from the supported rules for the valve and comparison case.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`
5. **Clamp all tank levels** to zero if negative.

---

## Supported Rules

### **Valve V1 (A-B)**
- **LOW (A < B)**: Δ = `[0, -1, 0, +1]`  
  *Example:* A=4, B=7 → B decreases by 1, D increases by 1.
- **EQUAL (A == B)**: Δ = `[0, +1, 0, 0]`  
  *Example:* A=7, B=7 → B increases by 1.
- **HIGH (A > B)**: Δ = `[+1, 0, -1, +1]`  
  *Example:* A=5, B=4 → A increases by 1, C decreases by 1, D increases by 1.

### **Valve V2 (B-C)**
- **HIGH (B > C)**: Δ = `[+1, -1, 0, -1]`  
  *Example:* B=9, C=5 → A increases by 1, B decreases by 1, D decreases by 1.
- **EQUAL (B == C)**: Δ = `[0, -1, 0, +1]`  
  *Example:* B=4, C=4 → B decreases by 1, D increases by 1.
- **LOW (B < C)**: Δ = `[0, 0, 0, +1]`  
  *Example:* B=6, C=8 → D increases by 1.

### **Valve V3 (C-D)**
- **LOW (C < D)**: Δ = `[0, 0, 0, -1]`  
  *Example:* C=5, D=6 → D decreases by 1.
- **EQUAL (C == D)**: Δ = `[+1, +1, 0, -1]`  
  *Example:* C=5, D=5 → A and B increase by 1, D decreases by 1.
- **HIGH (C > D)**: Δ = `[0, +1, -1, 0]`  
  *Example:* C=6, D=4 → B increases by 1, C decreases by 1.

---

## Applicability
- **Delta vectors apply to all four tanks** simultaneously, even if the valve connects only two tanks.
- **Tank levels are clamped to zero** if negative after applying deltas.
- Rules are derived from observed trajectories (H01-H20) and validated for specific comparison cases.

---

## Unresolved Cases
- **V1**:
  - **HIGH (A > B)**: Conflicting evidence in H15 (step 5) suggests possible exceptions when tanks reach zero.
- **V2**:
  - **LOW (B < C)**: No observed examples.
- **V3**:
  - **HIGH (C > D)**: Conflicting evidence in H15 (step 5) suggests possible exceptions.
  - **LOW (C < D)**: Confirmed in H03, H05, H07, H10, H12, H13, H17, H18.

---

## Observations
1. **Delta consistency**: Most rules are consistent across sources (e.g., V3's LOW case is `[0, 0, 0, -1]` in H03, H05, H07, H10, H12, H13, H17, H18).
2. **Edge cases**: 
   - If a delta would reduce a tank below zero, it is clamped to zero (e.g., H15's step 5).
   - Some deltas (e.g., V1's HIGH case) may behave differently when tank levels are at zero.
3. **Unobserved comparisons**: 
   - V1's EQUAL and LOW cases lack evidence.
   - V2's HIGH and LOW cases lack evidence.
   - V3's HIGH and LOW cases (except for confirmed LOW) lack evidence.

---

## Notes
- **Conflicting evidence**: For V1's HIGH case, H15 shows inconsistent deltas. This may indicate edge cases (e.g., tank levels at zero) or untested scenarios.
- **Unresolved rules**: Cases without observed examples cannot be inferred and may require additional data.
- **System-specific behavior**: Deltas affect all four tanks regardless of valve connections (e.g., V3's EQUAL case affects A and B).

---

## Example
**Before**: `[A=5, B=4, C=6, D=3]`  
**Valve**: V1  
**Comparison**: A > B (HIGH)  
**Delta**: `[+1, 0, -1, +1]`  
**Next State**:  
- A = `5 + 1 = 6`  
- B = `4 + 0 = 4`  
- C = `6 - 1 = 5`  
- D = `3 + 1 = 4`  
**Result**: `[6, 4, 5, 4]`  

---

## Resolved vs. Unresolved
| Valve | Comparison | Resolved | Unresolved | Notes |
|-------|------------|----------|------------|-------|
| V1    | LOW        | ✅       | ❌         | Confirmed in H03, H05, H07, H10, H12, H13, H17, H18 |
| V1    | EQUAL      | ❌       | ❌         | No evidence |
| V1    | HIGH       | ✅       | ❌         | Confirmed in H04, H15 (with edge case exceptions) |
| V2    | HIGH       | ✅       | ❌         | Confirmed in H04, H05, H10, H13, H15 |
| V2    | EQUAL      | ✅       | ❌         | Confirmed in H05, H10, H12, H18 |
| V2    | LOW        | ❌       | ❌         | No evidence |
| V3    | LOW        | ✅       | ❌         | Confirmed in H03, H05, H07, H10, H12, H13, H17, H18 |
| V3    | EQUAL      | ✅       | ❌         | Confirmed in H04, H05, H10, H13, H15 |
| V3    | HIGH       | ❌       | ❌         | No evidence |

---

## Final Notes
- Use the **resolved rules** for observed cases.
- For **unresolved cases**, assume the delta vector may differ and requires further testing.
- Always clamp tank levels to zero after applying deltas.