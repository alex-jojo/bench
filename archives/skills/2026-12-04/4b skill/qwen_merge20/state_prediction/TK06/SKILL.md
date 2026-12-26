

# Valve-Driven Tank Level Adjustments (Instance: TK06)

## Application Procedure
1. **Identify the opened valve** (V1, V2, or V3) and its assigned tanks.
2. **Compare the assigned tanks** before the valve is opened:
   - **HIGH**: Left tank > Right tank
   - **EQUAL**: Left tank = Right tank
   - **LOW**: Left tank < Right tank
3. **Apply the corresponding rule** for the valve and comparison.
4. **Clamp all tank levels to zero** if negative after changes.

---

## Conditional Rules

### **V1 (A & B)**
- **HIGH (A > B)**:  
  - **A increases by 1**, **B remains unchanged**.  
  - **C and D may change** (unverified, conflicting sources).  
- **LOW (A < B)**:  
  - **A decreases by 1**, **B remains unchanged**.  
- **EQUAL (A = B)**:  
  - **B decreases by 1**, **A remains unchanged** (supported by H02, H06, H10, H15).  
  - **Unverified**: Some sources suggest no change (H17, H18, H19, H20).  

---

### **V2 (B & C)**
- **HIGH (B > C)**:  
  - **C increases by 1**, **B remains unchanged**.  
  - **D may change** (unverified, conflicting sources).  
- **LOW (B < C)**:  
  - **C decreases by 1**, **B remains unchanged**.  
- **EQUAL (B = C)**:  
  - **No change** to B or C (supported by H02, H06, H10, H15).  
  - **Unverified**: Some sources suggest A increases (H01, H12, H14).  

---

### **V3 (C & D)**
- **HIGH (C > D)**:  
  - **C decreases by 1**, **D increases by 1**.  
  - **B may change** (unverified, conflicting sources).  
- **LOW (C < D)**:  
  - **D decreases by 1**, **C remains unchanged**.  
- **EQUAL (C = D)**:  
  - **No change** to C or D (supported by H02, H06, H10, H15).  
  - **Unverified**: Some sources suggest A increases (H12).  

---

## Unresolved Cases
1. **V1**:
   - **EQUAL (A = B)**: Conflicting evidence (B decreases or no change).  
   - **LOW (A < B)**: Some sources suggest B increases (H09, H15).  

2. **V2**:
   - **EQUAL (B = C)**: Conflicting evidence (no change or A increases).  
   - **LOW (B < C)**: Some sources suggest B increases (H09, H15).  

3. **V3**:
   - **EQUAL (C = D)**: Conflicting evidence (no change or A increases).  
   - **HIGH (C > D)**: Some sources suggest B changes (H01, H05).  

4. **Cross-Tank Effects**:  
   - **V1**: Changes to C/D (H01, H08).  
   - **V2**: Changes to D (H01, H05, H14).  
   - **V3**: Changes to B (H01, H05, H12).  

---

## Evidence Summary
- **Supported Rules**:  
  - V1 HIGH → A +1, B 0.  
  - V2 HIGH → C +1, B 0.  
  - V3 HIGH → C -1, D +1.  
  - V3 LOW → D -1, C 0.  
- **Unverified Rules**:  
  - V1 EQUAL, V2 EQUAL, V3 EQUAL, V3 HIGH (B changes).  
  - Cross-tank effects (e.g., V1 affecting C/D, V2 affecting D, V3 affecting B).  

---

## Notes
- **Clamping**: All tank levels must be clamped to zero if negative after changes.  
- **Conflict Resolution**: Conflicting rules (e.g., V3 HIGH affecting B) are marked as unverified.  
- **Data Inconsistencies**: Trajectories show anomalies (e.g., V2 HIGH affecting D, V3 EQUAL affecting A), suggesting potential errors or untested scenarios.  

This skill synthesizes observed patterns while acknowledging unresolved ambiguities. Further data is required to resolve conflicts.