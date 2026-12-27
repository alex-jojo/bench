

# Skill: Valve Delta Inference from Trajectory (Instance TK05)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) based on the task description.
2. **Determine comparison_case** from the original `before` state:
   - **HIGH**: Left tank > Right tank (e.g., A > B for V1)
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Retrieve delta vector** for the valve and comparison_case:
   - Use the rule table below. If no rule exists for a case, mark it as **unresolved**.
4. **Apply delta vector** to all four tanks [A, B, C, D] simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`
5. **Output the resulting state** after applying the delta.

---

## Conditional Rules

### **Valve V1 (A and B)**
| Comparison Case | Delta Vector       | Evidence/Examples                     | Notes |
|----------------|--------------------|----------------------------------------|-------|
| **HIGH** (A > B) | `[-1, +1, 0, 0]`   | Step 2 (before [5,4,3,7] → after [4,5,3,7]) | Confirmed in H01, H05, H07 |
| **EQUAL** (A = B) | `[-1, 0, 0, 0]`    | Step 4 (before [4,5,4,8] → after [3,4,5,9]) | Confirmed in H01, H03, H04 |
| **LOW** (A < B)  | `[-1, 0, 0, 0]`    | Step 5 (before [3,4,5,9] → after [2,4,6,9]) | Confirmed in H01, H03, H05 |  
| **Unresolved**   | -                  | No evidence for V1 in **HIGH** or **EQUAL** (H03) | Conflict in H03: Step 4 (EQUAL) vs Step 5 (LOW) |

---

### **Valve V2 (B and C)**
| Comparison Case | Delta Vector       | Evidence/Examples                     | Notes |
|----------------|--------------------|----------------------------------------|-------|
| **HIGH** (B > C) | `[0, 0, +1, 0]`    | Step 1 (before [5,4,3,7] → after [5,4,4,7]) | Confirmed in H01, H02, H04 |
| **EQUAL** (B = C) | `[-1, 0, +1, 0]`   | Step 2 (before [6,4,2,4] → after [5,3,4,4]) | Confirmed in H02, H03 |
| **LOW** (B < C)  | `[0, 0, +1, 0]`    | Step 4 (before [6,4,2,4] → after [5,3,3,4]) | Confirmed in H02, H03, H04 |  
| **Unresolved**   | -                  | No evidence for V2 in **EQUAL** (H03) or **HIGH** (H04) | Conflict in H03: Step 6 (LOW) vs Step 4 (LOW) |

---

### **Valve V3 (C and D)**
| Comparison Case | Delta Vector       | Evidence/Examples                     | Notes |
|----------------|--------------------|----------------------------------------|-------|
| **LOW** (C < D) | `[0, 0, +1, +1]`   | Step 3 (before [4,5,4,8] → after [4,4,5,9]) | Confirmed in H01, H02, H03 |
| **HIGH** (C > D) | `[0, 0, 0, -1]`    | Step 6 (before [7,3,6,5] → after [7,2,6,4]) | Confirmed in H02, H04, H06 |
| **EQUAL** (C = D) | `[0, 0, 0, +1]`    | Step 2 (before [6,4,2,4] → after [6,3,3,5]) | Confirmed in H02, H04, H10 |
| **Unresolved**   | -                  | No evidence for V3 in **HIGH** (H03), **EQUAL** (H04), or **LOW** (H03) | Inconsistent deltas in H03 (step 3: +2 for D) |

---

## Unresolved Cases
- **V1 (HIGH)**: No evidence in H03 (conflicting deltas in H03).
- **V2 (EQUAL)**: No evidence in H03 (conflicting deltas in H03).
- **V3 (HIGH)**: Inconsistent deltas in H03 (step 3: +2 for D).
- **V2 (HIGH)**: No evidence in H04 (conflicting deltas in H03).
- **V3 (EQUAL)**: No evidence in H04 (conflicting deltas in H03).
- **V1 (EQUAL)**: No evidence in H03 (conflicting deltas in H03).

---

## Notes
- All deltas apply simultaneously to all four tanks, with `max(0, before[i] + delta[i])`.
- Conflicting deltas in the same case (e.g., H03 for V1 LOW) indicate unresolved ambiguity.
- Trajectory inconsistencies (e.g., H03 step 3 for V3) may reflect errors in the data or untested rules.