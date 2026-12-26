

# Valve Action Skill for Instance TK10

## Application Procedure
1. **Identify the specified valve** (V1, V2, or V3) to open.
2. **Compare the assigned tanks** for the valve:
   - **V1**: A vs B
   - **V2**: B vs C
   - **V3**: C vs D
3. **Determine the comparison case**:
   - **HIGH** (left > right)
   - **EQUAL** (left = right)
   - **LOW** (left < right)
4. **Apply the corresponding delta vector** from the rule table below.
5. **Update all four tanks simultaneously** using `next_state[i] = max(0, before[i] + delta[i])`.

---

## Conditional Rules

### **V1 (A-B Valve)**
| Comparison Case | Delta Vector | Evidence Sources |
|-----------------|--------------|------------------|
| **HIGH (A > B)** | `[+1, 0, -1, +1]` | H04, H09, H13, H14, H15, H19, H20 |
| **LOW (A < B)** | `[0, -1, 0, +1]` | H01, H03, H06, H07, H11, H12, H17, H18 |
| **EQUAL (A = B)** | **Unresolved** | No observed rules in any source |

---

### **V2 (B-C Valve)**
| Comparison Case | Delta Vector | Evidence Sources |
|-----------------|--------------|------------------|
| **HIGH (B > C)** | `[+1, -1, 0, -1]` | H04, H09, H11, H13, H14, H15, H16, H20 |
| **LOW (B < C)** | `[0, 0, 0, +1]` | H03, H07, H12, H18 |
| **EQUAL (B = C)** | `[0, -1, 0, +1]` | H01, H08, H12, H18, H20 |

---

### **V3 (C-D Valve)**
| Comparison Case | Delta Vector | Evidence Sources |
|-----------------|--------------|------------------|
| **HIGH (C > D)** | `[0, +1, -1, 0]` | H01, H11, H14, H19 |
| **LOW (C < D)** | `[0, 0, 0, -1]` | H03, H06, H07, H11, H13, H17, H18, H20 |
| **EQUAL (C = D)** | `[+1, +1, 0, -1]` | H01, H04, H08, H14, H18, H20 |

---

## Unresolved Cases
- **V1**:
  - **EQUAL (A = B)**: No observed rules in any source.
  - **LOW (A < B)**: Confirmed in multiple sources (e.g., H01, H03), but no conflicting evidence.
- **V2**:
  - **EQUAL (B = C)**: Confirmed in H01, H08, H12, H18, H20.
  - **LOW (B < C)**: Confirmed in H03, H07, H12, H18.
  - **HIGH (B > C)**: Confirmed in H04, H09, H11, H13, H14, H15, H16, H20.
- **V3**:
  - **EQUAL (C = D)**: Confirmed in H01, H04, H08, H14, H18, H20.
  - **LOW (C < D)**: Confirmed in H03, H06, H07, H11, H13, H17, H18, H20.
  - **HIGH (C > D)**: Confirmed in H01, H11, H14, H19.

---

## Notes
- **Clamping to Zero**: All tank levels are clamped to ≥0 after applying deltas.
- **Unobserved Cases**: Rules for **V1 EQUAL** and **V2 HIGH** (in some sources) are unobserved. These scenarios should be tested separately.
- **Consistency**: No direct conflicts in observed rules across sources. Variations in untested cases remain plausible.