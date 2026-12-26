

# Valve Action Skill for Water Level Adjustment (Instance: TK11)

## Application Procedure

1. **Identify the Active Valve**  
   - Only the specified valve (V1, V2, or V3) is opened once. Other valves remain inactive.

2. **Determine Comparison Case**  
   - For the active valve, compare the assigned tanks:  
     - **V1 (A vs B):** Check if A > B (HIGH), A = B (EQUAL), or A < B (LOW).  
     - **V2 (B vs C):** Check if B > C (HIGH), B = C (EQUAL), or B < C (LOW).  
     - **V3 (C vs D):** Check if C > D (HIGH), C = D (EQUAL), or C < D (LOW).  

3. **Apply the Corresponding Delta Vector**  
   - Use the pre-defined delta vector for the valve and comparison case (see **Conditional Rules** below).  
   - Apply the delta to all four tanks simultaneously:  
     - `next_state[i] = max(0, before[i] + delta[i])`  
     - Negative levels are clamped to 0.

---

## Conditional Rules

### **V1 (A-B Valve)**  
| Comparison Case | Delta Vector | Notes |
|-----------------|--------------|-------|
| **HIGH (A > B)** | `[0, +1, 0, 0]` | B increases by 1. A, C, D unchanged. |
| **EQUAL (A = B)** | `[-1, +1, 0, 0]` | A decreases by 1, B increases by 1. |
| **LOW (A < B)** | `[+1, -1, 0, +1]` | A increases by 1, B decreases by 1, D increases by 1. |

**Unresolved Cases:**  
- No evidence for V1 in HIGH case affecting A or C (only B). Confirmed by H01, H08, H14, H17, H19, H20.  
- H05 reports conflicting behavior for V1 EQUAL case, but majority sources confirm the standard rule.

---

### **V2 (B-C Valve)**  
| Comparison Case | Delta Vector | Notes |
|-----------------|--------------|-------|
| **HIGH (B > C)** | `[0, 0, 0, -1]` | D decreases by 1. |
| **EQUAL (B = C)** | `[+1, -1, 0, +1]` | A increases by 1, B decreases by 1, D increases by 1. |
| **LOW (B < C)** | `[0, -1, 0, +1]` | B decreases by 1, D increases by 1. |

**Unresolved Cases:**  
- **EQUAL (B = C)** and **LOW (B < C)** are supported by H02, H09, H12, H14, H19, H20.  
- **HIGH (B > C)** is confirmed by H01, H06, H07, H12, H14, H18, H19.  
- **No evidence** for V2 in HIGH case affecting B or C (only D). Confirmed by H06, H18.

---

### **V3 (C-D Valve)**  
| Comparison Case | Delta Vector | Notes |
|-----------------|--------------|-------|
| **HIGH (C > D)** | `[0, -1, -1, 0]` | B and C decrease by 1. |
| **EQUAL (C = D)** | `[0, -1, +1, -1]` | B decreases by 1, C increases by 1, D decreases by 1. |
| **LOW (C < D)** | `[0, +1, 0, 0]` | B increases by 1. |

**Unresolved Cases:**  
- **EQUAL (C = D)** and **LOW (C < D)** are supported by H02, H09, H13, H17, H19.  
- **HIGH (C > D)** is confirmed by H01, H06, H08, H11, H16, H18.  
- **No evidence** for V3 in LOW case affecting C or D (only B). Confirmed by H02, H07, H19.

---

## Unresolved Cases

1. **V2 (B-C Valve):**  
   - No data for **EQUAL (B = C)** or **LOW (B < C)** in some trajectories (e.g., H01, H06, H15).  
   - Confirmed rules are based on H02, H09, H12, H14, H19, H20.

2. **V3 (C-D Valve):**  
   - No data for **EQUAL (C = D)** or **LOW (C < D)** in some trajectories (e.g., H01, H06, H15).  
   - Confirmed rules are based on H02, H09, H13, H17, H19.

3. **V1 (A-B Valve):**  
   - H05 reports a conflicting delta for EQUAL case (e.g., `[0, +1, 0, 0]`), but this is likely an outlier or data inconsistency.  
   - Majority sources confirm standard deltas for all cases.

---

## Limitations & Notes

- **Clamping to Zero:** All tank levels are clamped to 0 if negative.  
- **Unobserved Cases:** Rules for untested scenarios (e.g., V2 EQUAL, V3 LOW) are **not guaranteed** to apply universally.  
- **Conflicts:** If a trajectory reports a delta that contradicts the rules (e.g., H05 for V3), treat it as **evidence against** that specific outcome, not a general rule.  
- **Dependence on Trajectory:** Rules are derived from 20 trajectories (H01–H20), but some cases (e.g., V1 HIGH) may have unobserved side effects.  

---

## Example Application

**Input:**  
- Before: `[3, 5, 4, 2]`  
- Action: **V1 (A < B)**  

**Steps:**  
1. Compare A (3) and B (5): **LOW**.  
2. Apply delta `[+1, -1, 0, +1]`.  
3. Compute:  
   - A: `3 + 1 = 4`  
   - B: `5 - 1 = 4`  
   - C: `4 + 0 = 4`  
   - D: `2 + 1 = 3`  
4. Result: `[4, 4, 4, 3]`  

**Output:** `[4, 4, 4, 3]` ✅