---
name: state-prediction-tk06-h11
description: |
  Skill: Valve Adjustment Rules for Tank Levels
---

### Skill: Valve Adjustment Rules for Tank Levels

**Applicability:**  
This skill applies to the specific valve assignments and comparison criteria defined in the problem. It is derived from the observed trajectory (H11) and assumes the valve effects are deterministic based on tank comparisons before opening.

---

### **Valve-Specific Rules**

1. **Valve V1 (A and B):**  
   - **If A > B:**  
     - A increases by 1.  
     - B remains unchanged.  
   - **If A = B:**  
     - B decreases by 1.  
     - A remains unchanged.  
   - **If A < B:**  
     - A increases by 1.  
     - B remains unchanged.  

2. **Valve V2 (B and C):**  
   - **If B > C:**  
     - C increases by 1.  
     - B remains unchanged.  
     - **D decreases by 1** (observed in trajectory, though not directly tied to V2's connection).  
   - **If B = C:**  
     - No change (untested).  
   - **If B < C:**  
     - B increases by 1.  
     - C remains unchanged.  

3. **Valve V3 (C and D):**  
   - **If C > D:**  
     - D increases by 1.  
     - C decreases by 1.  
   - **If C = D:**  
     - No change (untested).  
   - **If C < D:**  
     - C increases by 1.  
     - D remains unchanged.  

---

### **Key Observations and Unresolved Cases**

- **Trajectory H11:**  
  - **Step 1 (V2):** B > C → C increases by 1, D decreases by 1 (unexplained D change).  
  - **Step 2 (V3):** C > D → D increases by 1, C decreases by 1.  
  - **Step 3 (V1):** A = B → B decreases by 1.  
  - **Step 4 (V1):** A > B → A increases by 1.  

- **Unresolved Cases:**  
  - **D's change in Step 1:** The decrease in D (from 2 to 1) when V2 is opened is not explained by V2's connection (B and C). This may indicate an error in the example or an untested rule involving indirect tank interactions.  
  - **Equal comparisons:** No explicit data for V2 or V3 when tanks are equal, so their behavior remains untested.  

---

### **Skill Validity and Limitations**

- **Supported Rules:**  
  The rules for V1 and V3 are consistent with the observed steps. For V2, the rule for B > C is confirmed, but the D change is unexplained.  

- **Untested Possibilities:**  
  - Equal comparisons for V2 and V3.  
  - Indirect tank interactions (e.g., D's change in Step 1).  

- **Future Applications:**  
  This skill can predict tank changes for V1 and V3 under the observed conditions. For V2, use the B > C rule, but note the unexplained D change as a potential outlier.  

---

### **Conclusion**

The skill captures deterministic valve effects based on tank comparisons, but unresolved cases (e.g., D's behavior) highlight the need for further testing. The rules are applicable for V1 and V3, while V2's behavior is partially validated.
