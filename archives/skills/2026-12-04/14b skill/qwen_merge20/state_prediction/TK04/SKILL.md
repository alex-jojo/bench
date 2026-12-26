

# Valve Action Skill for Water Level Prediction (Instance TK04)

## Application Procedure
1. **Identify the valve to open** (V1, V2, or V3).
2. **Compare the assigned tanks** before opening:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. **Classify the comparison** as HIGH (left > right), LOW (left < right), or EQUAL (left = right).
4. **Apply the corresponding rule** from the conditional rules below.
5. **Clamp any negative tank levels to 0** after applying changes.

---

## Conditional Rules

### **V1 (A ↔ B)**
- **HIGH (A > B):**  
  - **Effect:** A+1, B+0, C-1, D+1  
  - *Evidence:* H03, H06, H11, H15, H16, H17, H18  
- **LOW (A < B):**  
  - **Effect:** B+1, A+0, C+0, D+0  
  - *Evidence:* H02, H05, H09, H13, H19  
- **EQUAL (A = B):**  
  - **Unresolved** (No consistent rule observed across sources).  

### **V2 (B ↔ C)**
- **HIGH (B > C):**  
  - **Effect:** A+1, B-1, C+1, D+0  
  - *Evidence:* H07, H13, H17, H18  
- **LOW (B < C):**  
  - **Effect:** D+1, A+0, B+0, C+0  
  - *Evidence:* H02, H04, H08, H14, H19  
- **EQUAL (B = C):**  
  - **Effect:** B+1, C+1, A+0, D+0  
  - *Evidence:* H02, H07, H13, H17, H18  

### **V3 (C ↔ D)**
- **HIGH (C > D):**  
  - **Effect:** B-1, D+1, A+0, C+0  
  - *Evidence:* H06, H07, H18  
- **LOW (C < D):**  
  - **Effect:** A+1, C+1, D-1, B+0  
  - *Evidence:* H03, H11, H15, H18  
- **EQUAL (C = D):**  
  - **Effect:** D+1, A+0, B+0, C+0  
  - *Evidence:* H01, H05, H18  

---

## Unresolved Cases
- **V1 (EQUAL or LOW):**  
  - No consistent rule for A = B or A < B across sources (e.g., H04 Step 4 conflicts with H03).  
- **V2 (EQUAL):**  
  - Only observed in H02, H07, H13, H17, H18 (B and C both +1).  
- **V3 (HIGH):**  
  - Some sources (H01, H05) suggest D+1 for C = D, but others (H06, H07) suggest B-1, D+1 for C > D.  

---

## Notes
- **Conflicts:**  
  - V1 HIGH behavior in H04 Step 4 (B-1) contradicts the majority rule (A+1, C-1, D+1).  
  - V2 LOW behavior in H04 Step 7 (no change) may indicate edge case or data anomaly.  
- **Generalization:**  
  - Rules for HIGH/LOW are derived from majority-supported patterns.  
  - EQUAL cases require explicit testing for each valve.  
- **Edge Case Handling:**  
  - If any tank level would drop below 0 after a change, set it to 0.  

This skill synthesizes observed patterns while explicitly noting unresolved scenarios for safe application.