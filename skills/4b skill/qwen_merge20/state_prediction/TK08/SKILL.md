

# Valve Effects Based on Tank Comparisons (Instance: TK08)

## Application Procedure
When a valve is opened, determine the comparison between its assigned tanks (e.g., V1 compares A and B). Apply the corresponding rule for that comparison. Changes are applied simultaneously to the assigned tanks. If a resulting level is below zero, set it to zero. Unverified effects on unassigned tanks are treated as exceptions unless confirmed by evidence.

---

## Conditional Rules

### **V1 (A-B)**
- **LOW (A < B):**  
  - **B decreases by 1**.  
  - **A remains unchanged**.  
  - **Confirmed in** H01, H02, H03, H04, H05, H07, H08, H11, H14, H16, H19, H20.  

- **EQUAL (A = B):**  
  - **A increases by 1**, **B decreases by 1**.  
  - **Confirmed in** H05, H08, H12, H15, H20.  
  - **Unconfirmed in** H01, H06, H13, H17, H19.  

- **HIGH (A > B):**  
  - **B increases by 1**.  
  - **A remains unchanged**.  
  - **Confirmed in** H05, H08, H11, H14, H16, H19, H20.  

---

### **V2 (B-C)**
- **HIGH (B > C):**  
  - **B increases by 1**, **C decreases by 1**.  
  - **Confirmed in** H01, H02, H05, H07, H08, H11, H14, H16, H19, H20.  

- **EQUAL (B = C):**  
  - **B decreases by 1**, **C remains unchanged**.  
  - **Confirmed in** H02, H03, H06, H13, H17, H19.  
  - **Unconfirmed in** H07, H15, H16, H20.  

- **LOW (B < C):**  
  - **B decreases by 1**, **C remains unchanged**.  
  - **Confirmed in** H02, H03, H06, H13, H17, H19.  
  - **Unconfirmed in** H07, H08, H11, H14, H16.  

---

### **V3 (C-D)**
- **LOW (C < D):**  
  - **C decreases by 1**, **D increases by 1**.  
  - **Confirmed in** H01, H02, H04, H05, H07, H08, H11, H14, H16, H19, H20.  

- **HIGH (C > D):**  
  - **D decreases by 1**, **C remains unchanged**.  
  - **Confirmed in** H01, H05, H07, H17, H19, H20.  

- **EQUAL (C = D):**  
  - **No change to C or D**.  
  - **Confirmed in** H01, H02, H03, H07, H13, H15, H16, H19, H20.  
  - **Unconfirmed in** H03 (V3 affects A in EQUAL case).  

---

## Unresolved Cases

1. **V1 (EQUAL):**  
   - Conflicting evidence: Some sources (H05, H08, H12, H15, H20) confirm A+1, B-1; others (H01, H06, H13, H17, H19) say no change.  

2. **V2 (EQUAL/LOW):**  
   - For EQUAL, some sources (H02, H03, H06, H13, H17, H19) confirm B-1; others (H07, H15, H16, H20) say no change.  
   - For LOW, some sources (H02, H03, H06, H13, H17, H19) confirm B-1; others (H07, H08, H11, H14, H16) say no change.  

3. **V3 (EQUAL):**  
   - Conflicting evidence: Some sources (H03, H12) suggest A+1; others (H01, H02, H07, H13, H15, H16, H19, H20) say no change.  

4. **V1 (HIGH):**  
   - Confirmed in most sources (H05, H08, H11, H14, H16, H19, H20).  

5. **V2 (HIGH):**  
   - Confirmed in all sources.  

6. **V3 (LOW):**  
   - Confirmed in all sources.  

---

## Notes
- **Clamping:** Negative levels are clamped to zero.  
- **Unverified Effects:** Any changes to unassigned tanks (e.g., V3 affecting A in EQUAL) are treated as unconfirmed.  
- **Conflict Resolution:** Rules for untested comparisons (e.g., V2's EQUAL/LOW) are unresolved and require further evidence.  

This skill synthesizes confirmed rules and unresolved cases from all sources, prioritizing consistency where possible.