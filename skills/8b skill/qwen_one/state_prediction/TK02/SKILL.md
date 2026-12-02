

### Skill: Valve Impact Rules Based on Tank Comparisons

**Applicability:**  
This skill applies to scenarios where a single valve (V1, V2, or V3) is opened once, affecting four tanks (A, B, C, D) based on the comparison between the tanks it connects. The changes are determined by the comparison result (HIGH, EQUAL, LOW) and the valve's fixed four-tank effect.

---

### **Rules for Each Valve**

#### **Valve V1 (A and B):**
- **HIGH (A > B):**  
  - A: -1  
  - B: 0  
  - C: -1  
  - D: +1  
  *Example:* H01 (A=9 > B=8 → A-1, B0, C-1, D+1).

- **EQUAL (A == B):**  
  - A: +1  
  - B: 0  
  - C: 0  
  - D: -1  
  *Example:* H07 (A=5 == B=5 → A+1, B0, C0, D-1).

- **LOW (A < B):**  
  - A: +1  
  - B: 0  
  - C: 0  
  - D: 0  
  *Example:* H03 (A=6 < B=7 → A+1, B0, C0, D0).

---

#### **Valve V2 (B and C):**
- **HIGH (B > C):**  
  - A: -1  
  - B: 0  
  - C: +1  
  - D: 0  
  *Example:* H03 (B=6 < C=7 → LOW, but HIGH case would apply if B > C).

- **EQUAL (B == C):**  
  - A: 0  
  - B: -1  
  - C: +1  
  - D: 0  
  *Example:* H04 (B=8 == C=8 → A0, B-1, C+1, D0).

- **LOW (B < C):**  
  - A: -1  
  - B: +1  
  - C: 0  
  - D: +1  
  *Example:* H01 (B=7 < C=11 → A-1, B+1, C0, D+1).

---

#### **Valve V3 (C and D):**
- **HIGH (C > D):**  
  - A: 0  
  - B: 0  
  - C: -1  
  - D: +1  
  *Example:* H02 (C=8 > D=9 → C-1, D+1).

- **EQUAL (C == D):**  
  - A: 0  
  - B: 0  
  - C: +1  
  - D: -1  
  *Example:* H02 (C=8 == D=9 → C+1, D-1).

- **LOW (C < D):**  
  - A: 0  
  - B: 0  
  - C: +1  
  - D: 0  
  *Example:* H10 (C=4 < D=9 → C+1, D0).

---

### **Unresolved Cases**
- **Valve V2 EQUAL Case:**  
  In some trajectories (e.g., H02), the effect was [0, 0, +1, -1], while in others (e.g., H04), it was [0, -1, +1, 0]. This inconsistency suggests potential variations or unobserved patterns. Further data is needed to resolve this.

- **Valve V3 HIGH Case:**  
  The effect [0, 0, -1, +1] holds in most cases, but exceptions (e.g., H11) require verification.

---

### **Usage Example**
If **V2** is opened and **B < C** (e.g., B=7, C=11), apply:  
- A: -1  
- B: +1  
- C: 0  
- D: +1  
Result: [A-1, B+1, C, D+1].  

This skill enables prediction of tank levels after valve activation by comparing connected tanks and applying the fixed rules.