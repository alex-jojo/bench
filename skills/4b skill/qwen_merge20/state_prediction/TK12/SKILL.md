

# Skill: Predict Tank Levels After Valve Opening (Instance TK12)

## Application Procedure

1. **Identify the Valve**  
   - The specified valve is determined by the action (e.g., V1 for A-B, V2 for B-C, V3 for C-D).

2. **Determine Comparison Case**  
   - Compare the left and right tanks of the valve:  
     - **HIGH**: Left > Right  
     - **EQUAL**: Left == Right  
     - **LOW**: Left < Right  

3. **Apply Delta Vector**  
   - Use the delta vector for the valve and comparison case. If the comparison case is untested, apply the most supported rule from the trajectory.  
   - **Note**: Some deltas involve tanks outside the valve’s assigned pair (e.g., V3 affecting B in HIGH case).

4. **Update Tank Levels**  
   - Apply the delta to all four tanks simultaneously:  
     `next_state[i] = max(0, before[i] + delta[i])`  
   - Clamp negative values to zero.

---

## Conditional Rules

### **Valve V1 (A-B)**
- **HIGH (A > B)**: Delta `[-1, 0, 0, 0]`  
  - A decreases by 1, others unchanged.  
- **EQUAL (A = B)**: No evidence.  
- **LOW (A < B)**: No evidence.  

### **Valve V2 (B-C)**
- **LOW (B < C)**: Delta `[0, 0, +1, -1]`  
  - C increases by 1, D decreases by 1.  
- **HIGH (B > C)**: No evidence.  
- **EQUAL (B = C)**: No evidence.  

### **Valve V3 (C-D)**
- **HIGH (C > D)**: Delta `[0, +1, -1, 0]`  
  - B increases by 1, C decreases by 1.  
- **EQUAL (C = D)**: Delta `[0, 0, +1, 0]`  
  - C increases by 1.  
- **LOW (C < D)**: No evidence.  

---

## Unresolved Cases

- **V1 (EQUAL/LOW)**: No trajectory data.  
- **V2 (HIGH/EQUAL)**: No trajectory data.  
- **V3 (LOW)**: No trajectory data.  

---

## Anomalies and Conflicts

- **V3 in HIGH (C > D)**: Delta includes an unexpected increase in B (not part of C-D pair).  
- **V2 in LOW (B < C)**: Delta affects D, which is not part of B-C pair.  
- **V1 in HIGH (A > B)**: Delta affects C and D, which are not part of A-B pair.  

---

## Supported Rules

- **V1 HIGH**: `[-1, 0, 0, 0]`  
- **V2 LOW**: `[0, 0, +1, -1]`  
- **V3 HIGH**: `[0, +1, -1, 0]`  
- **V3 EQUAL**: `[0, 0, +1, 0]`  

---

## Notes

- **Delta Application**: All deltas are applied to all four tanks simultaneously, even if the valve controls only two.  
- **Clamping**: Negative values are clamped to zero.  
- **Unverified Cases**: Rules for untested comparison cases (e.g., V1 EQUAL, V2 HIGH, V3 LOW) remain uncertain.  

This skill synthesizes the majority-supported rules from the trajectory while highlighting unresolved cases and anomalies.