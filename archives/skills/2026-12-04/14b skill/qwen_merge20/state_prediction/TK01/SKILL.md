

# Valve Action Skill for TK01: Predicting Water Level Changes

## Application Procedure
1. **Identify Valve and Comparison State**:
   - For the given valve (V1, V2, or V3), determine the comparison state of its assigned tanks:
     - **HIGH**: Left tank > Right tank.
     - **LOW**: Left tank < Right tank.
     - **EQUAL**: Left tank = Right tank.
2. **Apply Corresponding Rule**:
   - Use the conditional rules below to compute the changes for all four tanks.
3. **Clamp Negative Levels**:
   - After applying changes, set any tank level below zero to zero.

---

## Conditional Rules

### **V1 (A-B)**
| Comparison | A | B | C | D |
|----------|---|---|---|---|
| **HIGH (A > B)** | +1 | 0 | +1 | 0 |
| **EQUAL (A = B)** | 0 | +1 | 0 | 0 |
| **LOW (A < B)** | -1 | +1 | -1 | 0 (Observed in H12) **or** -1 | +1 | 0 | 0 (Observed in H06, H07) **→ Unresolved Conflict** |

---

### **V2 (B-C)**
| Comparison | A | B | C | D |
|----------|---|---|---|---|
| **HIGH (B > C)** | 0 | +1 | 0 | +1 (Observed in H13, H18) |
| **EQUAL (B = C)** | 0 | 0 | +1 | 0 (Observed in H03, H11, H12) |
| **LOW (B < C)** | 0 | -1 | +1 | -1 (Observed in H08, H12, H17) |

---

### **V3 (C-D)**
| Comparison | A | B | C | D |
|----------|---|---|---|---|
| **HIGH (C > D)** | +1 | 0 | +1 | 0 (Observed in H13, H16, H18) |
| **EQUAL (C = D)** | 0 | 0 | 0 | +1 (Observed in H03, H11, H12) |
| **LOW (C < D)** | -1 | 0 | -1 | +1 (Observed in H01, H08, H17) |

---

## Unresolved Cases

### **V1 (A-B)**
- **LOW (A < B)**: Conflicting evidence between H12 (A-1, B+1, C-1) and H06/H07 (A-1, B+1, D-1). No consensus.
- **EQUAL (A = B)**: No evidence for changes to A or C (only B+1 is confirmed).

### **V2 (B-C)**
- **HIGH (B > C)**: Only observed in H13 and H18 (B+1, D+1). No evidence for changes to A or C.
- **EQUAL (B = C)**: Confirmed in H03, H11, H12 (C+1), but no data for A or D changes.

### **V3 (C-D)**
- **HIGH (C > D)**: Observed in H13, H16, H18 (A+1, C+1), but no data for B or D changes.
- **EQUAL (C = D)**: Confirmed in H03, H11, H12 (D+1), but no data for A or C changes.

---

## Notes
- **Clamping Rule**: After applying changes, any tank level below zero is set to zero.
- **Unresolved Conflicts**: Cases marked as unresolved (e.g., V1 LOW) are not guaranteed to follow the listed rules and require further testing.
- **Consensus Rules**: Rules with consistent evidence across multiple sources (e.g., V2 HIGH, V3 LOW) are prioritized. Others are flagged as unresolved.