

# Valve Action Prediction Skill for Water Level Control (TK01)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) and its assigned comparison pair:
   - **V1 (A-B):** Compare A and B
   - **V2 (B-C):** Compare B and C
   - **V3 (C-D):** Compare C and D

2. **Determine the comparison case** from the initial state:
   - **HIGH** if left > right
   - **EQUAL** if left = right
   - **LOW** if left < right

3. **Apply the corresponding delta vector** for the valve and comparison case (see Conditional Rules below). Apply all four deltas simultaneously.

4. **Clamp negative levels to zero** after applying the delta:
   - `next_state[i] = max(0, before[i] + delta[i])`

---

## Conditional Rules

### **V1 (A-B Valve)**
| Comparison | Delta Vector        | Supporting Sources                          | Notes |
|-----------|---------------------|---------------------------------------------|-------|
| **HIGH**  | `[+1, 0, +1, 0]`    | H01, H02, H03, H13, H16, H17, H19, H20     | Consistent across most sources. |
| **EQUAL** | `[0, +1, 0, 0]`     | H02, H03, H06, H07, H11, H12, H19          | Consistent. |
| **LOW**   | `[-1, +1, -1, 0]`   | H10, H11, H12                               | Conflicts with H06 ([-1, +1, 0, 0]). Uncertain behavior for C. |

---

### **V2 (B-C Valve)**
| Comparison | Delta Vector        | Supporting Sources                          | Notes |
|-----------|---------------------|---------------------------------------------|-------|
| **HIGH**  | `[0, +1, 0, +1]`    | H02, H13, H19                               | Consistent. |
| **EQUAL** | `[0, 0, +1, 0]`     | H02, H03, H06, H07, H11, H12, H19          | Consistent. |
| **LOW**   | `[0, -1, +1, -1]`   | H02, H06, H10, H11, H12, H19               | Consistent. |

---

### **V3 (C-D Valve)**
| Comparison | Delta Vector        | Supporting Sources                          | Notes |
|-----------|---------------------|---------------------------------------------|-------|
| **HIGH**  | `[+1, 0, +1, 0]`    | H01, H02, H03, H07, H13, H15, H19, H20     | Consistent. |
| **EQUAL** | `[0, 0, 0, +1]`     | H06, H07, H12, H13, H15, H19               | Consistent. |
| **LOW**   | `[-1, 0, -1, +1]`   | H01, H03, H10, H11, H12, H13, H14, H15, H19 | Conflicts with H04 ([0, 0, -1, +1]). Uncertain behavior for A. |

---

## Unresolved Cases

1. **V1 (A-B) LOW**:
   - Conflicting rules: `[-1, +1, 0, 0]` (H06) vs. `[-1, +1, -1, 0]` (H10, H11, H12).
   - **Uncertainty**: Whether C is affected during LOW cases.

2. **V3 (C-D) LOW**:
   - Conflicting rules: `[-1, 0, -1, +1]` (most sources) vs. `[0, 0, -1, +1]` (H04).
   - **Uncertainty**: Whether A is affected during LOW cases.

3. **V2 (B-C) HIGH**:
   - No observed data in H01–H20. Behavior unknown.

4. **V1 (A-B) EQUAL/LOW**:
   - Some sources (e.g., H01) do not test these cases.

5. **V3 (C-D) EQUAL/LOW**:
   - H04 provides alternative deltas not observed in other sources.

---

## Notes

- **Clamping to Zero**: Always apply `max(0, before[i] + delta[i])` to avoid negative levels.
- **Unobserved Cases**: Rules for untested comparison cases (e.g., V2 HIGH, V3 LOW) are **not generalized** and should be treated as **unknown** unless further evidence is available.
- **Conflicts**: Where rules conflict (e.g., V1 LOW, V3 LOW), prioritize the most frequently observed delta vector but **document uncertainty**.

---

## Example Usage

**Input**:  
- Before: `[A=9, B=5, C=10, D=9]`  
- Action: **V3 (C-D)**  
- Comparison: **C > D (HIGH)**  

**Steps**:
1. Identify V3 (C-D) and comparison (C > D = HIGH).
2. Apply delta `[+1, 0, +1, 0]`.
3. Update all tanks:  
   - A: `9 + 1 = 10`  
   - B: `5 + 0 = 5`  
   - C: `10 + 1 = 11`  
   - D: `9 + 0 = 9`  
4. Clamp: All values are ≥ 0.  

**Result**: `[10, 5, 11, 9]` ✅