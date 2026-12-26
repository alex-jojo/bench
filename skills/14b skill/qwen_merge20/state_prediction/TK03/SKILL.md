

# Valve Action Prediction Skill for Instance TK03

## Application Procedure
1. **Identify the specified valve (V1, V2, or V3)** based on the action input.
2. **Compare the relevant tanks** before opening the valve:
   - V1: Compare A (left) vs B (right)
   - V2: Compare B (left) vs C (right)
   - V3: Compare C (left) vs D (right)
3. **Determine the comparison case**:
   - HIGH: Left > Right
   - EQUAL: Left = Right
   - LOW: Left < Right
4. **Apply the corresponding delta** from the rules below.
5. **Update all tanks simultaneously** using the formula:  
   `next_state[i] = max(0, before[i] + delta[i])`

---

## Conditional Rules

### Valve V1 (A-B)
| Comparison Case | Delta (A, B, C, D) | Evidence Sources |
|------------------|---------------------|------------------|
| **HIGH (A > B)** | `[+1, 0, 0, 0]`     | H01, H03, H05, H07, H08, H13, H15, H17, H18, H19, H20 |
| **LOW (A < B)**  | `[0, +1, 0, -1]`    | H01, H14, H17, H19, H20 |
| **EQUAL (A = B)**| `[+1, -1, -1, 0]` (H12) or `[+1, 0, 0, 0]` (H09) | H09, H12 |

> **Unresolved Cases**:  
> - V1 in EQUAL (A = B) has conflicting rules. Use `[+1, -1, -1, 0]` if H12 applies, or `[+1, 0, 0, 0]` if H09 applies.  
> - V1 in EQUAL/LOW is untested in some sources (H02, H04, H06, H10, H11, H16).

---

### Valve V2 (B-C)
| Comparison Case | Delta (A, B, C, D) | Evidence Sources |
|------------------|---------------------|------------------|
| **HIGH (B > C)** | `[0, 0, 0, +1]`     | H02, H04, H07, H11, H16, H19 |
| **EQUAL (B = C)** | `[-1, 0, -1, 0]`    | H01, H06, H07, H11, H12, H16, H19 |
| **LOW (B < C)**  | `[-1, -1, +1, 0]`   | H02, H03, H05, H06, H08, H12, H13, H16, H18 |

> **Unresolved Cases**:  
> - V2 in LOW (B < C) has conflicting rules in H02 ([-1, -1, +1, 0]) and H08 (untested).  
> - V2 in EQUAL/HIGH is confirmed, but LOW may vary depending on untested edge cases.

---

### Valve V3 (C-D)
| Comparison Case | Delta (A, B, C, D) | Evidence Sources |
|------------------|---------------------|------------------|
| **HIGH (C > D)** | Unresolved          | H08, H13 (untested) |
| **EQUAL (C = D)** | `[-1, 0, -1, 0]`    | H01, H06, H07, H11, H12, H16, H19 |
| **LOW (C < D)**  | `[-1, +1, +1, 0]`   | H01, H06, H11, H13, H14, H16, H19, H20 |

> **Unresolved Cases**:  
> - V3 in HIGH (C > D) has no observed data.  
> - V3 in EQUAL (C = D) may have inconsistent A behavior (H20: A-1 if >0, but clamped to 0 otherwise).

---

## Unresolved Cases Summary

| Valve | Comparison Case | Status | Notes |
|-------|------------------|--------|-------|
| V1    | EQUAL (A = B)  | **Conflict** | H09: [ +1, 0, 0, 0 ]; H12: [ +1, -1, -1, 0 ] |
| V1    | LOW (A < B)    | **Confirmed** | [ 0, +1, 0, -1 ] (H01, H14, H17, H19, H20) |
| V2    | LOW (B < C)    | **Confirmed** | [ -1, -1, +1, 0 ] (H02, H03, H05, H06, H08, H12, H16, H18) |
| V2    | EQUAL (B = C)  | **Confirmed** | [ -1, 0, -1, 0 ] (H01, H06, H07, H11, H12, H16, H19) |
| V3    | EQUAL (C = D)  | **Confirmed** | [ -1, 0, -1, 0 ] (H01, H06, H07, H11, H12, H16, H19) |
| V3    | LOW (C < D)    | **Confirmed** | [ -1, +1, +1, 0 ] (H01, H06, H11, H13, H14, H16, H19, H20) |
| V3    | HIGH (C > D)   | **Unobserved** | No evidence (H08, H13) |
| V1    | HIGH (A > B)   | **Confirmed** | [ +1, 0, 0, 0 ] (H01, H03, H05, H07, H08, H13, H15, H17, H18, H19, H20) |

---

## Notes
- **Clamping to zero** is enforced for all tanks after applying deltas.
- **Unresolved cases** (e.g., V1 EQUAL, V3 HIGH) should be treated as exceptions and require additional testing.
- **Conflicting rules** (e.g., V1 EQUAL) should be resolved based on the most frequently observed pattern or context-specific evidence.