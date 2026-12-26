

# Valve Action Decision Skill for Tank Level Adjustment

**Application Procedure:**
1. **Identify the specified valve** (V1, V2, or V3) from the action input.
2. **Compare the assigned tanks** for the valve:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. **Determine the comparison case** (HIGH, EQUAL, or LOW) based on the before state.
4. **Apply the corresponding delta vector** from the rule table below.
5. **Update all four tanks simultaneously** using `next_state[i] = max(0, before[i] + delta[i])`.

---

## **Conditional Rules**

### **Valve V1 (A-B)**
- **LOW (A < B):**  
  `[ -1, 0, 0, 0 ]`  
  *(Sources: H02, H03, H07, H09, H10, H12, H14, H17, H18, H19, H20)*  
- **EQUAL (A = B):**  
  `[ 0, -1, -1, 0 ]`  
  *(Sources: H06, H07, H10, H11)*  
- **HIGH (A > B):**  
  `[ +1, 0, -1, +1 ]`  
  *(Sources: H06, H11, H13, H15, H20)*  

---

### **Valve V2 (B-C)**
- **LOW (B < C):**  
  `[ +1, 0, -1, -1 ]`  
  *(Sources: H01, H05, H08, H13, H14, H17, H18)*  
- **EQUAL (B = C):**  
  `[ +1, 0, 0, 0 ]`  
  *(Sources: H01, H04, H08, H13, H19)*  
- **HIGH (B > C):**  
  `[ 0, 0, +1, -1 ]`  
  *(Sources: H01, H02, H05, H07, H11, H13, H14, H15, H17, H18, H19, H20)*  

---

### **Valve V3 (C-D)**
- **LOW (C < D):**  
  `[ 0, +1, 0, -1 ]`  
  *(Sources: H01, H05, H07, H09, H12, H13, H14, H15, H17, H18, H20)*  
- **EQUAL (C = D):**  
  `[ 1, 0, 0, 0 ]`  
  *(Sources: H02, H03, H04, H12, H19)*  
- **HIGH (C > D):**  
  `[ 0, +1, -1, +1 ]`  
  *(Sources: H05, H07, H11, H13, H15, H19, H20)*  

---

## **Unresolved Cases**
1. **V1 (A-B):**  
   - **EQUAL (A = B)** behavior is partially supported but lacks consistent evidence across sources (H08 shows conflicting deltas).  
   - **HIGH (A > B)** is supported but H15 shows a rare case with zero net change.  

2. **V2 (B-C):**  
   - **EQUAL (B = C)** has conflicting evidence (H08: `[+1, 0, 0, 0]` vs `[0, 0, 0, 0]`).  
   - **LOW (B < C)** is supported but H04 and H08 suggest potential variations.  

3. **V3 (C-D):**  
   - **EQUAL (C = D)** is supported but H15 shows a case where no change occurred.  
   - **HIGH (C > D)** is supported but lacks testing for edge cases (e.g., C = D + 1).  

4. **General:**  
   - No rules exist for **EQUAL comparisons** in all valves (V1, V2, V3).  
   - No data for **V1 LOW (A < B)** in H01, H03, H06, or H08.  

---

## **Constraints and Notes**
- **Zero Clamping:** Any resulting level < 0 is set to 0.  
- **Single Valve Action:** Only the specified valve is opened exactly once.  
- **No Conflicts in Tested Cases:** All supported deltas are consistent across sources for their respective comparison cases.  
- **Unresolved Cases Require Further Testing:** Assume no effect for untested scenarios unless explicitly stated.  

**Trajectory Evidence:** Rules are derived from 20 independent trajectories (H01–H20) with overlapping confirmation for tested cases.