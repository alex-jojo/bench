

# Skill: Valve Delta Rules for TK03 Instance

## Application Procedure

1. **Identify the specified valve (V1, V2, or V3) based on the tank pair it controls.**
2. **Compare the assigned tanks before the valve opens:**
   - **LOW**: Left tank < Right tank
   - **EQUAL**: Left tank = Right tank
   - **HIGH**: Left tank > Right tank
3. **Determine the delta vector for the valve and comparison case using the rules below.**
4. **Apply the delta vector to all four tanks simultaneously:**
   - `next_state[i] = max(0, before[i] + delta[i])`

---

## Conditional Rules

### **Valve V1 (A-B)**
- **HIGH (A > B)**: `Delta = [1, 0, 0, 0]`  
  - Example: A=8, B=5 → A+1, B unchanged.
- **EQUAL (A = B)**: `Delta = [1, -1, 0, 0]`  
  - Example: A=7, B=7 → A+1, B-1.
- **LOW (A < B)**: `Delta = [0, +1, 0, -1]`  
  - Example: A=5, B=9 → B+1, D-1.

**Unresolved**: V1's EQUAL and LOW cases are partially supported (e.g., H09, H12, H17, H19), but some sources (H18) report conflicting deltas. These cases require further validation.

---

### **Valve V2 (B-C)**
- **EQUAL (B = C)**: `Delta = [-1, 0, -1, 0]`  
  - Example: B=8, C=8 → A-1, C-1.
- **HIGH (B > C)**: `Delta = [0, 0, 0, +1]`  
  - Example: B=8, C=7 → D+1.
- **LOW (B < C)**: `Delta = [0, -1, +1, 0]`  
  - Example: B=5, C=9 → B-1, C+1.

**Unresolved**: V2's LOW case is inconsistently reported (H02, H05, H06, H11, H12, H13, H15, H18). H18 reports a conflicting delta `[0, 0, +1, 0]` for V2 LOW, which may be an error or untested scenario.

---

### **Valve V3 (C-D)**
- **EQUAL (C = D)**: `Delta = [-1, 0, -1, 0]`  
  - Example: C=7, D=7 → A-1, C-1.
- **LOW (C < D)**: `Delta = [-1, +1, +1, 0]`  
  - Example: C=6, D=8 → A-1, B+1, C+1.
- **HIGH (C > D)**: `Delta = [0, 0, -1, 0]`  
  - Example: C=10, D=7 → C-1.

**Unresolved**: V3's HIGH case is inconsistently reported (H02, H03, H05, H06, H07, H08, H10, H11, H12, H16, H19). H18 reports a conflicting delta `[0, 0, 0, 0]` for V3 HIGH, which may be an error or untested scenario.

---

## Unresolved Cases

| Valve | Comparison Case | Conflicting Rules | Notes |
|-------|------------------|--------------------|-------|
| V1    | EQUAL            | H09, H12, H17, H19 | Some sources report [1, -1, 0, 0]; others report [1, 0, 0, 0]. |
| V1    | LOW              | H01, H11, H17, H19 | H18 reports [0, +1, 0, 0] (conflict). |
| V2    | LOW              | H02, H05, H06, H11, H12, H13, H15, H18 | H18 reports [0, 0, +1, 0] (conflict). |
| V3    | HIGH             | H02, H03, H05, H06, H07, H08, H10, H11, H12, H16, H19 | H18 reports [0, 0, 0, 0] (conflict). |
| V2    | HIGH             | H02, H05, H06, H07, H10, H15, H16, H19 | H18 reports [0, 0, +1, 0] (conflict). |
| V3    | EQUAL            | H01, H03, H05, H06, H07, H08, H10, H11, H12, H16, H19 | H18 reports [0, 0, 0, 0] (conflict). |

---

## Notes
- **Delta vectors apply to all four tanks** even if the valve affects only two tanks. For example, V1 (A-B) changes all four tanks with its delta.
- **Negative values are clamped to zero** after applying deltas.
- **Unresolved cases** require further data to confirm or refine rules. The current skill reflects the most supported patterns but acknowledges inconsistencies in untested scenarios.