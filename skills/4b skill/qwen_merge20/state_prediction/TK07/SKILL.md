

# Valve Delta Rules for [A,B,C,D] Tanks (Instance: TK07)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) based on the task.
2. **Determine the comparison case** for the valve's assigned tanks:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Retrieve the delta vector** for the valve and comparison case from the rules below.
4. **Apply the delta vector** to all four tanks simultaneously:
   - `next_state[i] = max(0, before[i] + delta[i])`

---

## Supported Rules

### **Valve V1 (A/B)**
- **HIGH (A > B)** → Delta: `[0, -1, 0, 0]`  
  (B decreases by 1; A, C, D unchanged)
- **EQUAL (A = B)** → Delta: `[1, 1, 0, -1]`  
  (A and B increase by 1; D decreases by 1)
- **LOW (A < B)** → Delta: `[0, -1, 0, 0]`  
  (B decreases by 1; A, C, D unchanged)

### **Valve V2 (B/C)**
- **HIGH (B > C)** → Delta: `[0, 0, -1, 0]`  
  (C decreases by 1; B, A, D unchanged)
- **EQUAL (B = C)** → Delta: `[-1, 0, 0, +1]`  
  (A decreases by 1; D increases by 1; B/C unchanged)
- **LOW (B < C)** → Delta: `[0, +1, -1, 0]`  
  (B increases by 1; C decreases by 1; A, D unchanged)

### **Valve V3 (C/D)**
- **LOW (C < D)** → Delta: `[0, 0, 0, 0]`  
  (No change; C/D unchanged)
- **EQUAL (C = D)** → Delta: `[0, +1, +1, 0]`  
  (B and C increase by 1; A, D unchanged)
- **HIGH (C > D)** → Delta: `[1, -1, +1, 0]`  
  (A increases by 1; B decreases by 1; C increases by 1; D unchanged)

---

## Unresolved Cases

1. **V3 (C/D)**:
   - **LOW (C < D)**: Conflicting deltas exist (e.g., `[0, -1, 0, 0]` in H06 vs. `[0, 0, 0, 0]` in H02). The trajectory in H02 shows B decreasing when V3 is opened with C=8 and D=10 (LOW), which contradicts the valve's assigned tanks (C/D only).
   - **HIGH (C > D)**: No evidence in the provided trajectories.

2. **V2 (B/C)**:
   - **EQUAL (B = C)**: Some sources (e.g., H02, H06) show deltas affecting A and D, which conflicts with the problem's constraint that only B/C are affected.
   - **LOW (B < C)**: No consistent rule across sources (e.g., H03, H06, H10).

3. **V1 (A/B)**:
   - **EQUAL (A = B)**: Some sources (e.g., H02, H06) show deltas affecting D, which is not assigned to V1.
   - **LOW (A < B)**: No consistent rule across sources.

4. **V3 (C/D)**:
   - **HIGH (C > D)**: No evidence in the provided trajectories.
   - **EQUAL (C = D)**: Some sources (e.g., H06, H10) show deltas affecting B, which is not assigned to V3.

---

## Notes on Conflicts and Exceptions

- **Delta vectors may affect non-assigned tanks** in some cases (e.g., V2's EQUAL case in H02 affects A and D). This is an unresolved inconsistency.
- **Unverified deltas** exist for cases like V3's HIGH (C > D) and V2's HIGH (B > C) in some sources.
- **Trajectory data inconsistencies** (e.g., H02's V3 LOW case affecting B) suggest potential errors in the example or untested rules.

---

## Conclusion

The rules for **V1 (HIGH)**, **V2 (HIGH)**, and **V3 (LOW)** are supported by multiple sources. However, **V1 (EQUAL)**, **V2 (EQUAL/LOW)**, and **V3 (HIGH/EQUAL)** remain unresolved due to conflicting data or lack of evidence. The skill should prioritize the most consistent rules and explicitly note unresolved cases where the trajectory data is ambiguous.