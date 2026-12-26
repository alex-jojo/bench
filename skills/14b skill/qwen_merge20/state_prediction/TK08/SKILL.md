

# Valve Action Skill for Water Level Prediction (Instance TK08)

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) and its assigned tanks:
   - **V1**: A-B
   - **V2**: B-C
   - **V3**: C-D

2. **Determine the comparison case** from the original before state:
   - **LOW**: Left tank < Right tank (e.g., A < B for V1)
   - **EQUAL**: Left tank = Right tank (e.g., B = C for V2)
   - **HIGH**: Left tank > Right tank (e.g., C > D for V3)

3. **Apply the corresponding change vector** for the valve and comparison case. If no rule exists for the case, the outcome is **unresolved**.

4. **Apply all four updates simultaneously** using the formula:  
   `next_state[i] = max(0, before[i] + delta[i])`  
   (Negative values are clamped to 0.)

---

## Conditional Rules

### **V1 (A-B Valve)**
| Comparison Case | Delta Vector | Supporting Sources |
|------------------|---------------|--------------------|
| **LOW (A < B)** | `[0, -1, 0, +1]` | H01, H02, H04, H07, H09, H11, H14, H15, H17, H18, H20 |
| **EQUAL (A = B)** | `[+1, -1, -1, 0]` | H08, H12, H13, H15, H18 |
| **HIGH (A > B)** | `[0, +1, 0, 0]` | H05, H08, H11, H15, H18 |

---

### **V2 (B-C Valve)**
| Comparison Case | Delta Vector | Supporting Sources |
|------------------|---------------|--------------------|
| **HIGH (B > C)** | `[-1, +1, -1, 0]` | H01, H04, H05, H07, H11, H14, H15, H18, H20 |
| **EQUAL (B = C)** | `[-1, -1, 0, 0]` | H01, H02, H06, H07, H10, H13, H16, H17 |
| **LOW (B < C)** | `[0, -1, 0, 0]` | H02, H09, H16, H17, H19 |

---

### **V3 (C-D Valve)**
| Comparison Case | Delta Vector | Supporting Sources |
|------------------|---------------|--------------------|
| **LOW (C < D)** | `[-1, 0, -1, +1]` | H01, H04, H07, H09, H11, H14, H17, H19, H20 |
| **EQUAL (C = D)** | `[+1, 0, 0, 0]` | H03, H06, H12, H13 |
| **HIGH (C > D)** | `[-1, 0, 0, -1]` | H08, H12 |

---

## Unresolved Cases

1. **V1 (A-B):**
   - **EQUAL (A = B)**: Confirmed by H08, H12, H13, H15, H18.
   - **HIGH (A > B)**: Confirmed by H05, H08, H11, H15, H18.
   - **LOW (A < B)**: Confirmed by multiple sources.

2. **V2 (B-C):**
   - **EQUAL (B = C)**: Confirmed by H01, H02, H06, H07, H10, H13, H16, H17.
   - **LOW (B < C)**: Confirmed by H02, H09, H16, H17, H19.
   - **HIGH (B > C)**: Confirmed by H01, H04, H05, H07, H11, H14, H15, H18, H20.

3. **V3 (C-D):**
   - **LOW (C < D)**: Confirmed by H01, H04, H07, H09, H11, H14, H17, H19, H20.
   - **EQUAL (C = D)**: Confirmed by H03, H06, H12, H13 (but H12 also shows `[-1, 0, 0, -1]` for HIGH, which may conflict).
   - **HIGH (C > D)**: Confirmed by H08, H12 (but no other sources support this case).

---

## Notes

- **Clamping Rule**: All changes are applied simultaneously, and any resulting level below 0 is set to 0.
- **Unresolved Conflicts**: 
  - **V3 (C-D) EQUAL**: H03, H06, H12, H13 suggest `[+1, 0, 0, 0]`, but H12 also shows `[-1, 0, 0, -1]` for HIGH. Further testing is required.
  - **V3 (C-D) HIGH**: Only supported by H08 and H12. No other sources confirm this case.
- **Generalization**: Rules are based on observed transitions. Unresolved cases (e.g., V3 EQUAL/HIGH, V2 LOW/HIGH) require additional evidence to confirm or refute.