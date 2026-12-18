

```markdown
# Valve Delta Rules for Tank Level Prediction (TK05)

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3).  
2. **Compare the connected tanks** (A-B for V1, B-C for V2, C-D for V3) to determine the comparison case:  
   - **HIGH**: Left tank > Right tank  
   - **EQUAL**: Left tank == Right tank  
   - **LOW**: Left tank < Right tank  
3. **Retrieve the delta vector** for the valve and comparison case (see "Supported Rules").  
4. **Apply the delta vector** to all four tanks simultaneously:  
   - `next_state[i] = max(0, before[i] + delta[i])`  
   - Clamp to zero if negative.  

---

## Supported Rules

### **Valve V1 (A & B)**
- **HIGH (A > B):** Δ = [-1, +1, 0, +1]  
  *Example:* A=5→4, B=4→5, C=4→4, D=7→8.  
- **EQUAL (A = B):** Δ = [-1, 0, 0, 0]  
  *Example:* A=4→3, B=4→4, C=5→5, D=9→9.  
- **LOW (A < B):** Δ = [-1, 0, +1, 0]  
  *Example:* A=3→2, B=4→4, C=5→6, D=9→9.  

### **Valve V2 (B & C)**
- **HIGH (B > C):** Δ = [0, 0, +1, 0]  
  *Example:* B=4→4, C=3→4, A=5→5, D=7→7.  
- **EQUAL (B = C):** Δ = [-1, 0, +1, -1]  
  *Example:* B=7→6, C=7→8, A=8→7, D=2→1.  
- **LOW (B < C):** Δ = [0, -1, +1, 0]  
  *Example:* B=6→5, C=8→9, A=4→4, D=11→11.  

### **Valve V3 (C & D)**
- **HIGH (C > D):** Δ = [0, -1, 0, -1]  
  *Example:* C=7→7, D=3→2, B=8→7, A=8→8.  
- **EQUAL (C = D):** Δ = [0, 0, 0, +1]  
  *Example:* C=9→9, D=9→10, B=8→8, A=9→9.  
- **LOW (C < D):** Δ = [0, -1, +1, +1]  
  *Example:* C=4→5, D=8→9, B=5→4, A=4→4.  

---

## Unresolved Cases
- **Valve V1 EQUAL/LOW**: Confirmed in multiple sources (H01, H03, H06, H11, H13, H15).  
- **Valve V2 HIGH/LOW**: Confirmed in H02, H04, H06, H12, H15.  
- **Valve V3 HIGH/EQUAL**: Confirmed in H04, H06, H12, H13, H15.  
- **Valve V2 EQUAL**: Confirmed in H02, H06, H09, H11.  
- **Valve V3 LOW**: Confirmed in H01, H03, H06, H09, H11, H15.  

**Unresolved**:  
- **Valve V1 HIGH**: Confirmed in H01, H05, H11, H15.  
- **Valve V2 HIGH**: No data in H01, H02, H03, H04, H05, H06, H07, H08, H09, H10, H11, H12, H13, H14, H16, H17, H18, H19.  
- **Valve V3 HIGH**: Confirmed in H04, H06, H12, H13, H15.  

---

## Key Observations
- **Delta vectors apply to all four tanks** simultaneously, regardless of valve connectivity.  
- **Clamping to zero**: If any tank's level drops below zero after applying deltas, set it to zero.  
- **Consistency**: Rules for V1 (HIGH/LOW), V2 (HIGH/LOW/EQUAL), and V3 (HIGH/LOW/EQUAL) are validated across multiple sources.  
- **Unresolved cases** (e.g., V2 HIGH, V3 HIGH) require additional data for generalization.  

## Caveats
- **Rule specificity**: Rules are derived from observed trajectories and may not generalize to untested scenarios.  
- **Conflict resolution**: If multiple rules apply to the same case, prioritize the most frequently observed delta vector.  
- **Budget exhaustion**: If a submission fails (reward=0), it does not invalidate the derived rules for observed cases.  

``` 

This skill synthesizes all supported rules, clarifies unresolved cases, and provides a structured procedure for predicting tank levels after valve activation.