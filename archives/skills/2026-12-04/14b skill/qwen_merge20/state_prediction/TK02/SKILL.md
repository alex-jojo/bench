

# Valve Action Skill for Water Level Adjustment

This skill defines how to adjust water levels in tanks A, B, C, and D based on the valve opened and the comparison state between the connected tanks. All changes occur simultaneously, and negative levels are clamped to zero.

---

## **Application Procedure**

1. **Identify the valve** being opened (V1, V2, or V3).
2. **Compare the assigned tanks** for the valve:
   - **V1 (A-B):** Compare A and B.
   - **V2 (B-C):** Compare B and C.
   - **V3 (C-D):** Compare C and D.
3. **Apply the corresponding rule** based on the comparison result (HIGH, EQUAL, or LOW).
4. **Clamp any negative levels to zero** after applying changes.

---

## **Conditional Rules**

### **V1 (A-B)**
| Comparison | Effect on Tanks |
|----------|-----------------|
| **LOW (A < B)** | `[A+1, B+0, C+0, D+0]` |
| **EQUAL (A = B)** | `[A+1, B+0, C+0, D-1]` |
| **HIGH (A > B)** | `[A-1, B+0, C-1, D+1]` |

> ⚠️ **Note:** Source H13 suggests increasing B instead of A for LOW (A < B), but this conflicts with 17+ other sources. The majority rule (increase A) is prioritized here.

---

### **V2 (B-C)**
| Comparison | Effect on Tanks |
|----------|-----------------|
| **LOW (B < C)** | `[A-1, B+1, C+0, D+1]` |
| **EQUAL (B = C)** | **Conflicting Rules**<br>Option 1: `[A+0, B+0, C+1, D-1]` (H02, H05, H11, H12)<br>Option 2: `[A-1, B-1, C+1, D+0]` (H17) |
| **HIGH (B > C)** | **Conflicting Rules**<br>Option 1: `[A-1, B+0, C+0, D+0]` (15+ sources)<br>Option 2: No change (H14, H18, H19) |

> ⚠️ **Unresolved:** No consensus exists for EQUAL or HIGH cases of V2. Use Option 1 (decrease A) unless evidence contradicts it.

---

### **V3 (C-D)**
| Comparison | Effect on Tanks |
|----------|-----------------|
| **LOW (C < D)** | `[A-1, B+0, C-1, D+0]` |
| **EQUAL (C = D)** | **Conflicting Rules**<br>Option 1: `[A-1, B-1, C+1, D+0]` (H01, H11, H12, H17)<br>Option 2: `[A+0, B+0, C+1, D-1]` (H02) |
| **HIGH (C > D)** | `[A+0, B+0, C+1, D+0]` |

> ⚠️ **Unresolved:** No consensus exists for EQUAL cases of V3. Use Option 1 (decrease A/B) unless evidence contradicts it.

---

## **Unresolved Cases**

1. **V2 (B-C):**
   - **EQUAL (B = C):** Conflicting rules between `[A+0, B+0, C+1, D-1]` and `[A-1, B-1, C+1, D+0]`.
   - **HIGH (B > C):** Conflicting between `[A-1]` and no change.

2. **V3 (C-D):**
   - **EQUAL (C = D):** Conflicting between `[A-1, B-1, C+1, D+0]` and `[A+0, B+0, C+1, D-1]`.

3. **V1 (A-B):**
   - **LOW (A < B):** Source H13 suggests increasing B instead of A (conflict with 17+ sources).

---

## **Example Usage**

**Input:** `[A=2, B=3, C=4, D=5]`, open **V2 (B-C)** (B=3 < C=4)  
**Comparison:** LOW  
**Action:** `[A-1, B+1, C+0, D+1]` → `[1, 4, 4, 6]`

**Input:** `[A=5, B=5, C=5, D=5]`, open **V1 (A-B)** (EQUAL)  
**Action:** `[A+1, B+0, C+0, D-1]` → `[6, 5, 5, 4]`

---

## **Notes**

- **Clamping:** If a change results in a negative value (e.g., `[A=0, B=1]` → `[A-1, ...]`), set the level to `0`.
- **Conflict Resolution:** Use the majority-supported rules unless evidence contradicts them. Unresolved cases require further testing.
- **Exceptions:** H13 and H14/H18/H19 represent rare or conflicting scenarios. Apply the majority rule unless specific evidence indicates otherwise.