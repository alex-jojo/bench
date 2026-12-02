

### Skill: Valve Impact Rules Based on Tank Comparison

#### **Rules for Each Valve**
Each valve modifies the levels of its connected tanks based on the comparison between the left and right tanks. The changes are applied simultaneously, and any resulting level below zero is clamped to zero.

---

### **Valve V1 (A and B)**
- **If A > B (HIGH):**  
  - **A decreases by 1**  
  - **B increases by 1**  
- **If A == B (EQUAL):**  
  - **A increases by 1**  
  - **B increases by 1**  
- **If A < B (LOW):**  
  - **A increases by 1**  
  - **B decreases by 1**  

**Example:**  
- Trajectory **H05** (initial [2,2,2,5], open V1):  
  - A and B are equal → A and B both increase by 1 → [3,3,2,5].  
  - D is not directly affected by V1, but the example shows D increases by 1. This suggests an unaccounted system-wide effect, which may be a **counterexample** to this rule.  

---

### **Valve V2 (B and C)**
- **If B > C (HIGH):**  
  - **B decreases by 1**  
  - **C increases by 1**  
- **If B == C (EQUAL):**  
  - **B decreases by 1**  
  - **C increases by 1**  
- **If B < C (LOW):**  
  - **B increases by 1**  
  - **C decreases by 1**  

**Example:**  
- Trajectory **H01** (initial [9,8,8,9], open V2):  
  - B and C are equal → B decreases by 1, C increases by 1 → [9,7,9,9].  
  - However, the example shows B and C remain unchanged, and D increases by 1. This is a **counterexample**, suggesting an unexplained system-wide adjustment.  

---

### **Valve V3 (C and D)**
- **If C > D (HIGH):**  
  - **C decreases by 1**  
  - **D increases by 1**  
- **If C == D (EQUAL):**  
  - **C increases by 1**  
  - **D increases by 1**  
- **If C < D (LOW):**  
  - **C increases by 1**  
  - **D decreases by 1**  

**Example:**  
- Trajectory **H02** (initial [8,8,3,3], open V3):  
  - C and D are equal → C increases by 1, D increases by 1 → [8,8,4,4].  
  - The example shows C increases by 1, D remains the same. This is a **counterexample**, indicating an unexplained system-wide adjustment.  

---

### **Unresolved Cases**
1. **System-Wide Adjustments:**  
   - Some examples (e.g., H01, H02, H05) show changes to tanks not directly connected to the opened valve. This suggests additional rules or unaccounted system behavior, which may require further analysis.  
2. **Equal Comparison Behavior:**  
   - For V1 and V2, equal comparisons sometimes lead to no change (H01), while other times they trigger increases (H02, H03). This inconsistency requires further validation.  

---

### **Applicability**
- **Valid for:** Most trajectories where tank comparisons are clear and adjustments are localized to connected tanks.  
- **Unresolved:** Cases where non-connected tanks change or equal comparisons yield inconsistent outcomes.  

**Note:** This skill assumes localized adjustments and may require refinement for edge cases.