

# **Valve Delta Rules for TK02 Instance**

## **Application Procedure**
1. **Identify the specified valve** (V1, V2, or V3) and its connected tanks (A-B, B-C, or C-D).  
2. **Determine the comparison case** based on the `before` state:  
   - **HIGH** if left tank > right tank (e.g., A > B for V1).  
   - **EQUAL** if left = right.  
   - **LOW** if left < right.  
3. **Apply the delta vector** for the valve and comparison case (see rules below).  
4. **Update all four tanks** using `next_state[i] = max(0, before[i] + delta[i])`.  

---

## **Conditional Rules**
### **Valve V1 (A-B)**
- **HIGH (A > B):**  
  - Delta: `[-1, 0, -1, +1]`  
  - *Example:* Step 2 (before [9,8,11,9] → [8,8,10,10]).  
- **EQUAL (A = B):**  
  - Delta: `[+1, 0, 0, -1]`  
  - *Example:* Step 4 (before [7,7,11,10] → [8,7,11,9]).  
- **LOW (A < B):**  
  - Delta: `[+1, 0, 0, 0]`  
  - *Example:* Step 5 (before [1,7,11,8] → [2,7,11,8]).  

### **Valve V2 (B-C)**
- **LOW (B < C):**  
  - Delta: `[-1, +1, 0, +1]`  
  - *Example:* Step 1 (before [10,7,11,8] → [9,8,11,9]).  
- **HIGH (B > C):**  
  - Delta: `[-1, 0, 0, 0]`  
  - *Example:* Step 4 (before [7,7,11,10] → [6,7,11,10]).  
- **EQUAL (B = C):**  
  - Delta: `[0, 0, +1, -1]`  
  - *Example:* Step 1 (before [8,5,7,9] → [7,6,7,10]).  

### **Valve V3 (C-D)**
- **LOW (C < D):**  
  - Delta: `[-1, 0, -1, 0]`  
  - *Example:* Step 3 (before [8,8,10,10] → [7,7,11,10]).  
- **EQUAL (C = D):**  
  - Delta: `[-1, -1, +1, 0]`  
  - *Example:* Step 3 (before [8,8,10,10] → [7,7,11,10]).  
- **HIGH (C > D):**  
  - Delta: `[0, 0, +1, 0]`  
  - *Example:* Step 5 (before [8,7,11,9] → [8,7,12,9]).  

---

## **Unresolved Cases**
- **V1 EQUAL/HIGH**: No evidence for `EQUAL` (A = B) or `HIGH` (A > B) in some sources (e.g., H01, H03).  
- **V2 EQUAL/HIGH**: Only `LOW` (B < C) and `HIGH` (B > C) are confirmed; `EQUAL` (B = C) is partially observed.  
- **V3 EQUAL/HIGH**: Only `LOW` (C < D) and `EQUAL` (C = D) are confirmed; `HIGH` (C > D) is untested.  

---

## **Key Notes**
- **Delta vectors apply to all four tanks** simultaneously, even if the valve connects only two.  
- **Negative values are clamped to 0** (e.g., `max(0, before[i] + delta[i])`).  
- **Rules are based on observed data** from trajectories (H01–H20). Unresolved cases may behave differently.  
- **Symmetry assumptions** (e.g., V1 HIGH = -V1 LOW) are not explicitly validated.  

---

## **Example Workflow**
**Input:**  
- `before` = [9, 8, 11, 9]  
- `action` = V1  

**Steps:**  
1. **Comparison Case**: A (9) > B (8) → **HIGH**.  
2. **Delta**: `[-1, 0, -1, +1]`.  
3. **Update**:  
   - A: `max(0, 9 + (-1)) = 8`  
   - B: `max(0, 8 + 0) = 8`  
   - C: `max(0, 11 + (-1)) = 10`  
   - D: `max(0, 9 + 1) = 10`  
**Output:** `[8, 8, 10, 10]`  

---

## **Limitations**
- **Unresolved cases** (e.g., V1 EQUAL) require additional data.  
- **Conflicts** in delta vectors (e.g., V2 LOW in H04) suggest potential errors or untested scenarios.  
- **Symmetry assumptions** for unobserved cases may not hold.  

This skill applies to the observed cases in the trajectories and does not generalize to untested scenarios.