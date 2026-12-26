

```markdown
# Valve Action Prediction Skill (Instance TK06)

## Application Procedure

1. **Identify the valve action (V1, V2, or V3)** and the **before-state tank levels [A, B, C, D]**.
2. **Compare the assigned tanks** for the valve:
   - V1: Compare A (left) and B (right)
   - V2: Compare B (left) and C (right)
   - V3: Compare C (left) and D (right)
3. **Classify the comparison** as HIGH (left > right), EQUAL (left = right), or LOW (left < right).
4. **Apply the valve-specific rule** for the observed comparison state. Only the specified valve opens; other valves remain inactive.
5. **Simultaneously update all tank levels** based on the rule. Clamp any level below zero to 0.

---

## Conditional Rules

### **V1 (A-B comparison)**
- **HIGH (A > B):**  
  - A +1, B 0, C -1, D +1  
  - *Evidence:* H01, H06, H07, H08, H14, H15, H20  
- **LOW (A < B):**  
  - A -1, B 0, C 0, D 0  
  - *Evidence:* H08, H13, H16, H17, H18, H19  
- **EQUAL (A = B):**  
  - Unresolved (no consistent rule across sources).  
  - *Note:* H06 shows B-1 and C-1; H11 shows B-1; H15 shows A+1.  

---

### **V2 (B-C comparison)**
- **HIGH (B > C):**  
  - A 0, B 0, C +1, D -1  
  - *Evidence:* H01, H04, H05, H06, H07, H08, H14, H15, H17, H18, H20  
- **EQUAL (B = C):**  
  - A +1, B 0, C 0, D 0  
  - *Evidence:* H01, H04, H06, H12, H16  
- **LOW (B < C):**  
  - A +1, B 0, C -1, D -1  
  - *Evidence:* H05, H08, H13, H14  

---

### **V3 (C-D comparison)**
- **HIGH (C > D):**  
  - A 0, B +1, C -1, D +1  
  - *Evidence:* H01, H05, H07, H14, H19  
- **LOW (C < D):**  
  - A 0, B +1, C 0, D -1  
  - *Evidence:* H01, H04, H05, H07, H08, H12, H13, H14, H17, H18, H20  
- **EQUAL (C = D):**  
  - A +1, B 0, C 0, D 0  
  - *Evidence:* H01, H02, H12, H16  

---

## Unresolved Cases

1. **V1 (EQUAL):**  
   - No consistent rule. H06, H11, H15 show conflicting behaviors (A+1, B-1, C-1, etc.).  
2. **V2 (LOW):**  
   - H05, H08, H13, H14 show A+1, C-1, D-1, but H02 shows inconsistent data.  
3. **V3 (EQUAL):**  
   - H01, H02, H12, H16 show A+1, but H19 shows no change.  
4. **Cross-Tank Effects:**  
   - Some trajectories (H02, H10, H15) show changes to non-connected tanks (e.g., V3 affecting B). This may indicate data inconsistencies or unmodeled interactions.  

---

## Notes

- **Clamping:** If any tank level becomes negative after applying changes, set it to 0.  
- **Conflict Resolution:** Rules derived from multiple consistent sources (e.g., V2 HIGH) take precedence.  
- **Unresolved Cases:** Treat as unknown unless explicitly observed in the provided trajectories.  
```