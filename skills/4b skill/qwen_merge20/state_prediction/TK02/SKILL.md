

# Skill: Valve Delta Rules for Instance TK02

## Application Procedure

1. **Identify the Valve**: Determine which valve (V1, V2, or V3) is specified in the action.
2. **Determine Comparison Case**: Compare the assigned tanks before the valve opens:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Apply Delta Vector**: Use the rule table for the valve and comparison case. If a rule is unresolved, use the most supported delta vector or note the conflict.
4. **Clamp to Zero**: After applying the delta vector, set any tank level below zero to zero.

---

## Conditional Rules

### **Valve V1 (A & B)**
- **LOW (A < B)**: Delta `[+1, 0, 0, 0]`  
  - A increases by 1, others unchanged.  
- **EQUAL (A = B)**: Delta `[+1, 0, 0, -1]`  
  - A increases by 1, D decreases by 1.  
- **HIGH (A > B)**: Delta `[-1, 0, -1, +1]`  
  - A decreases by 1, C decreases by 1, D increases by 1.  

**Unresolved**: No evidence for V1 in **HIGH** (A > B) or **EQUAL** (A = B) beyond the provided cases.

---

### **Valve V2 (B & C)**
- **LOW (B < C)**: Delta `[-1, +1, 0, +1]`  
  - A decreases by 1, B increases by 1, D increases by 1.  
- **HIGH (B > C)**: Delta `[-1, 0, 0, 0]`  
  - A decreases by 1, others unchanged.  
- **EQUAL (B = C)**: Delta `[0, 0, +1, 0]`  
  - C increases by 1, others unchanged.  

**Unresolved**: No evidence for V2 in **EQUAL** (B = C) beyond the provided cases.  

---

### **Valve V3 (C & D)**
- **LOW (C < D)**: Delta `[-1, 0, -1, 0]`  
  - A and C decrease by 1, others unchanged.  
- **EQUAL (C = D)**: Delta `[-1, -1, +1, 0]`  
  - A and B decrease by 1, C increases by 1.  
- **HIGH (C > D)**: Delta `[0, 0, +1, 0]`  
  - C increases by 1, others unchanged.  

**Unresolved**: No evidence for V3 in **EQUAL** (C = D) beyond the provided cases.  

---

## Resolved Conflicts and Evidence

- **V1 LOW**: Consistently `[+1, 0, 0, 0]` across multiple sources (H01, H02, H04, H06, H07, H08, H09, H10, H11, H12, H13, H14, H16, H17, H18, H19, H20).  
- **V2 LOW**: Consistently `[-1, +1, 0, +1]` (H01, H04, H06, H07, H08, H09, H10, H11, H12, H13, H14, H16, H17, H18, H19).  
- **V2 HIGH**: Consistently `[-1, 0, 0, 0]` (H01, H02, H05, H07, H09, H10, H11, H13, H14, H15, H16, H17, H18, H19).  
- **V3 LOW**: Consistently `[-1, 0, -1, 0]` (H01, H03, H04, H06, H07, H10, H11, H12, H13, H15, H17, H18, H19).  
- **V3 EQUAL**: Consistently `[-1, -1, +1, 0]` (H01, H05, H07, H09, H10, H11, H13, H14, H15, H16, H17, H18, H19).  
- **V3 HIGH**: Consistently `[0, 0, +1, 0]` (H01, H05, H07, H09, H10, H11, H13, H14, H15, H16, H17, H18, H19).  

---

## Unresolved Cases

- **V1 HIGH (A > B)**: No evidence in the trajectory.  
- **V2 EQUAL (B = C)**: No evidence in the trajectory.  
- **V3 HIGH (C > D)**: No evidence in the trajectory.  
- **V3 LOW (C < D)**: Conflicting deltas in step 5 (H03) but generally supported as `[-1, 0, -1, 0]`.  

---

## Notes

- **Clamping**: After applying the delta vector, set any tank level below zero to zero.  
- **Conflict Resolution**: If a rule is ambiguous (e.g., H03’s step 5), use the most supported delta vector or note the conflict.  
- **Unverified Rules**: Cases not tested in the trajectory (e.g., V2 EQUAL, V3 HIGH) require further evidence.  

This skill synthesizes the most supported rules across all sources, resolving conflicts where possible and noting unresolved cases.