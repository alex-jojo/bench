

```markdown
# Valve Action Skill for Tank Level Adjustment

## Application Procedure

1. **Identify the Valve to Open** (V1, V2, or V3).
2. **Compare the Assigned Tanks**:
   - **V1 (A-B)**: Compare A and B.
   - **V2 (B-C)**: Compare B and C.
   - **V3 (C-D)**: Compare C and D.
3. **Determine the Comparison State**:
   - **HIGH**: Left tank > Right tank.
   - **EQUAL**: Left tank = Right tank.
   - **LOW**: Left tank < Right tank.
4. **Apply the Corresponding Changes**:
   - Use the rules below based on the valve and comparison state.
   - Clamp any resulting tank level to **0** if it would be negative.
5. **Execute All Changes Simultaneously**.

---

## Conditional Rules

### **V1 (A-B Valve)**
- **HIGH (A > B):**  
  - `A -= 1`  
  - `C += 1`  
  - `D -= 1`  
  *(Observed in H03, H08, H11, H15, H16, H18)*

- **EQUAL (A = B):**  
  - `A -= 1`  
  *(Observed in H07, H11, H13, H16)*

- **LOW (A < B):**  
  - `A -= 1`  
  - `C += 1`  
  *(Observed in H01, H06, H11, H13, H16, H19, H20)*

---

### **V2 (B-C Valve)**
- **HIGH (B > C):**  
  - `A += 1`  
  - `B -= 1`  
  - `D -= 1`  
  *(Observed in H03, H06, H07, H12, H18)*

- **EQUAL (B = C):**  
  - `C += 1`  
  *(Observed in H12)*

- **LOW (B < C):**  
  - `C += 1`  
  - `D -= 1`  
  *(Observed in H12, H15, H19, H20)*

---

### **V3 (C-D Valve)**
- **EQUAL (C = D):**  
  - `C += 1`  
  *(Observed in H01, H02, H07, H12, H13, H17, H18)*

- **HIGH (C > D):**  
  - `B += 1`  
  - `C -= 1`  
  *(Observed in H01, H03, H07, H08, H09, H11, H12, H15, H17, H18, H19, H20)*

- **LOW (C < D):**  
  - `A += 1`  
  - `B += 1`  
  - `C -= 1`  
  *(Observed in H03, H06, H10, H19)*  
  - **Unresolved**: Some trajectories (e.g., H12) show `D` unchanged, while others show `D -= 1`. This discrepancy remains unconfirmed.

---

## Unresolved Cases

1. **V3 (C-D Valve) - LOW (C < D):**  
   - Conflicting evidence on whether `D` decreases by 1 or remains unchanged.  
   - **No definitive rule**; assume `D` remains unchanged unless further data confirms otherwise.

2. **V1 (A-B Valve) - EQUAL (A = B):**  
   - Some sources (e.g., H16) show `D` unchanged, while others may imply different behaviors.  
   - **No evidence** for changes to `B` or `D` in this case.

3. **V2 (B-C Valve) - EQUAL (B = C):**  
   - Only H12 explicitly shows `C += 1`.  
   - **No data** on whether other tanks (A or D) are affected.

4. **V3 (C-D Valve) - EQUAL (C = D):**  
   - While `C += 1` is consistent, **no data** confirms whether other tanks are affected.

---

## Notes

- **Clamping**: Any tank level below zero is set to **0** after applying changes.
- **Unresolved Cases**: Treat as **unknown** unless further evidence is provided. Avoid assuming effects for untested scenarios.
- **Conflict Resolution**: Prioritize rules with **multiple independent confirmations** (e.g., V1 HIGH, V2 HIGH, V3 EQUAL). Conflicting rules (e.g., V3 LOW) are explicitly noted.
```