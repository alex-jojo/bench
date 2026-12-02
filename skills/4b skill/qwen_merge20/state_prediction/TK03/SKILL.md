

```markdown
# Valve-Driven Tank Level Changes Based on Comparisons

## Application Procedure
1. **Determine the valve to open** based on the specified action (V1, V2, V3).
2. **Compare the two tanks** associated with the valve:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Apply the corresponding rule** for the valve and comparison:
   - Changes occur simultaneously for all affected tanks.
   - If a tank level would go below zero, set it to zero.
4. **Repeat** for each valve action in the sequence.

---

## Conditional Rules

### **Valve V1 (A ↔ B)**
- **HIGH (A > B)**:  
  - **A increases by +1**, **B remains unchanged**.  
- **EQUAL (A = B)**:  
  - **Unresolved**: Some sources indicate **A+1, B-1**; others show **no change**.  
- **LOW (A < B)**:  
  - **B increases by +1**, **A remains unchanged**.

### **Valve V2 (B ↔ C)**
- **EQUAL (B = C)**:  
  - **B and C both decrease by -1**.  
- **HIGH (B > C)**:  
  - **Unresolved**: Some sources say **no change**, others indicate **D increases by +1** (conflicting with valve assignment).  
- **LOW (B < C)**:  
  - **B decreases by -1**, **C increases by +1**.

### **Valve V3 (C ↔ D)**
- **EQUAL (C = D)**:  
  - **C decreases by -1**, **D remains unchanged**.  
- **LOW (C < D)**:  
  - **C increases by +1**, **D remains unchanged**.  
- **HIGH (C > D)**:  
  - **Unresolved**: Some sources indicate **C decreases by -1**, others suggest **D increases by +1** (conflicting with valve assignment).

---

## Unresolved Cases
- **V1 EQUAL (A = B)**: Conflicting evidence between sources (e.g., H02: A+1, B-1; H05: no change).  
- **V2 HIGH (B > C)**: Conflicting outcomes (e.g., H01: no change; H04: D+1).  
- **V3 HIGH (C > D)**: Conflicting outcomes (e.g., H03: C-1; H04: D+1).  
- **V2 EQUAL (B = C)**: Conflicting evidence (e.g., H01: C-1; H07: D+1).  
- **V1 LOW (A < B)**: Some sources (e.g., H02, H05) confirm B+1, while others (e.g., H17) suggest A-1.  

---

## Notes
- **Clamping**: If any tank level becomes negative after changes, set it to zero.  
- **Unverified**: All unresolved cases remain uncertain and require further data to confirm.  
- **Conflict Resolution**: When rules conflict, prioritize the most frequently supported cases (e.g., V2 LOW, V3 EQUAL, V1 HIGH).  

```