

# Valve Action Rules for TK09 Instance

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) from the task.
2. **Determine the comparison case** (HIGH, EQUAL, or LOW) based on the **before** state:
   - **V1 (A-B):** Compare A and B.
   - **V2 (B-C):** Compare B and C.
   - **V3 (C-D):** Compare C and D.
3. **Apply the corresponding delta vector** from the rules table below.
4. **Update all four tanks simultaneously** using the formula:
   ```
   next_state[i] = max(0, before[i] + delta[i])
   ```

---

## Conditional Rules

### Valve V1 (A-B)
| Comparison Case | Delta Vector        | Description                                  |
|-----------------|---------------------|----------------------------------------------|
| **LOW (A < B)** | `[0, -1, -1, 0]`   | B and C decrease by 1.                     |
| **EQUAL (A = B)** | `[0, 0, -1, 0]`   | C decreases by 1.                          |
| **HIGH (A > B)** | `[0, -1, +1, +1]` | B decreases by 1; C and D increase by 1.   |

### Valve V2 (B-C)
| Comparison Case | Delta Vector        | Description                                  |
|-----------------|---------------------|----------------------------------------------|
| **LOW (B < C)** | `[0, 0, 0, +1]`   | D increases by 1.                          |
| **EQUAL (B = C)** | `[-1, 0, +1, 0]` | A decreases by 1; C increases by 1.        |
| **HIGH (B > C)** | `[0, +1, -1, +1]` | B increases by 1; C decreases by 1; D increases by 1. |

### Valve V3 (C-D)
| Comparison Case | Delta Vector        | Description                                  |
|-----------------|---------------------|----------------------------------------------|
| **LOW (C < D)** | `[-1, 0, 0, +1]`   | A decreases by 1; D increases by 1.        |
| **EQUAL (C = D)** | `[-1, -1, +1, 0]` | A and B decrease by 1; C increases by 1.   |
| **HIGH (C > D)** | `[0, 0, +1, 0]`   | C increases by 1.                          |

---

## Unresolved Cases

- **V1 (A-B):** No evidence for **EQUAL** (A = B) or **LOW** (A < B) in some sources (e.g., H05, H13). However, H19 confirms **EQUAL** and H05/H13 confirm **HIGH**.
- **V2 (B-C):** No evidence for **EQUAL** (B = C) in H02 or **LOW** (B < C) in H06. However, H01, H06, H11 confirm **EQUAL**, and H05, H16, H19 confirm **LOW**.
- **V3 (C-D):** No evidence for **HIGH** (C > D) in H02 or **EQUAL** (C = D) in H12. However, H02, H14, H20 confirm **HIGH**, and H02, H07, H20 confirm **EQUAL**.

---

## Notes

- Rules are derived from **majority-supported patterns** across all 20 sources. Conflicts (e.g., H12's V2 HIGH delta) are resolved by aligning with consistent evidence (e.g., H13's V2 HIGH delta).
- **Unresolved cases** are explicitly noted where no evidence exists in the sources. These should be treated as **plausible but unconfirmed** until further testing.
- **Zero-boundary check**: All tank levels are clamped to non-negative integers after applying deltas.