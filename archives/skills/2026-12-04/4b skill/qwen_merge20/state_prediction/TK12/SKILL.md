

# Skill: Valve Effects Based on Tank Comparisons

## Application Procedure

When a valve is opened, compare the assigned tanks based on their current values (HIGH, EQUAL, or LOW). Apply the corresponding changes to all four tanks simultaneously, ensuring no tank level drops below zero.

---

## Conditional Rules

### **V1 (A & B)**
- **HIGH (A > B):**  
  - A decreases by 1  
  - B remains unchanged  
  - C increases by 1  
  - D decreases by 1  
  *(Supported by H02, H05, H06, H16. Conflicting with H03, H07, H15 for C/D changes.)*

- **EQUAL (A = B):**  
  - A decreases by 1  
  - B remains unchanged  
  - C and D remain unchanged  
  *(Supported by H03, H07, H15, H20.)*

- **LOW (A < B):**  
  - A decreases by 1  
  - B remains unchanged  
  - C increases by 1  
  - D remains unchanged  
  *(Supported by H06, H16. Conflicting with H03, H07, H15 for C/D changes.)*

---

### **V2 (B & C)**
- **HIGH (B > C):**  
  - B decreases by 1  
  - C remains unchanged  
  - D decreases by 1  
  *(Supported by H02, H05, H18. Conflicting with H03, H15, H20.)*

- **EQUAL (B = C):**  
  - B remains unchanged  
  - C increases by 1  
  - D remains unchanged  
  *(Supported by H05, H12, H18.)*

- **LOW (B < C):**  
  - C increases by 1  
  - B remains unchanged  
  - D decreases by 1  
  *(Supported by H02, H05, H12. Conflicting with H03, H15, H20.)*

---

### **V3 (C & D)**
- **HIGH (C > D):**  
  - C decreases by 1  
  - D remains unchanged  
  - B increases by 1  
  *(Supported by H05, H12, H18. Conflicting with H03, H15, H20.)*

- **EQUAL (C = D):**  
  - C increases by 1  
  - D remains unchanged  
  - B remains unchanged  
  *(Supported by H05, H12, H18.)*

- **LOW (C < D):**  
  - D decreases by 1  
  - C remains unchanged  
  - B decreases by 1  
  *(Supported by H09, H15, H20. Conflicting with H03, H12, H18.)*

---

## Unresolved Cases

1. **V1's LOW comparison** (A < B):  
   - Some sources (H03, H07, H15) suggest A increases by 1, B remains unchanged.  
   - Others (H06, H16) suggest A decreases by 1, C increases by 1, D remains unchanged.  
   - **Conflict**: No consensus on A's change or C/D behavior.

2. **V2's HIGH comparison** (B > C):  
   - Some sources (H02, H05, H18) suggest B-1, C same, D-1.  
   - Others (H03, H15, H20) suggest B-1, C same, D same.  
   - **Conflict**: No consensus on D's change.

3. **V3's LOW comparison** (C < D):  
   - Some sources (H09, H15, H20) suggest D-1, C same, B-1.  
   - Others (H03, H12, H18) suggest D-1, C same, B same.  
   - **Conflict**: No consensus on B's change.

4. **V3's HIGH comparison** (C > D):  
   - Some sources (H05, H12, H18) suggest C-1, D same, B+1.  
   - Others (H03, H15, H20) suggest C-1, D same, B same.  
   - **Conflict**: No consensus on B's change.

---

## Notes

- **Clamping to Zero**: If any tank level drops below zero after changes, set it to zero.  
- **Observed Patterns**: Most rules align with the majority of sources, but conflicts remain for specific comparisons (e.g., V1 LOW, V2 HIGH, V3 LOW).  
- **Unverified Scenarios**: The role of EQUAL comparisons for all valves is untested in the provided data.  

This skill synthesizes the most supported rules while acknowledging unresolved conflicts. Use the observed patterns for known cases, and treat conflicting outcomes as evidence for further investigation.