

# Valve Action Decision Skill for Instance TK04

## Application Procedure

1. **Identify the specified valve** (V1, V2, or V3) from the action input.
2. **Determine the comparison case** based on the "before" state:
   - For V1: Compare A vs B (HIGH, LOW, EQUAL)
   - For V2: Compare B vs C (HIGH, LOW, EQUAL)
   - For V3: Compare C vs D (HIGH, LOW, EQUAL)
3. **Look up the change vector** from the rules table below.
4. **Apply the vector to all four tanks** simultaneously using:  
   `next_state[i] = max(0, before[i] + delta[i])`

---

## Conditional Rules (Confirmed by Multiple Sources)

| Valve | Comparison Case | Delta Vector | Evidence |
|-------|------------------|--------------|----------|
| **V1 (A-B)** | **HIGH (A > B)** | `[+1, 0, -1, +1]` | H01, H03, H04, H06, H07, H11, H14, H16, H17, H18 |
| **V1 (A-B)** | **LOW (A < B)** | `[0, +1, 0, 0]` | H02, H09, H10, H12, H13, H14, H19 |
| **V1 (A-B)** | **EQUAL (A = B)** | `[-1, 0, +1, 0]` | H02, H05, H12 |
| **V2 (B-C)** | **HIGH (B > C)** | `[+1, -1, +1, 0]` | H01, H03, H04, H07, H11, H14, H16, H17, H18, H20 |
| **V2 (B-C)** | **LOW (B < C)** | `[0, 0, 0, +1]` | H01, H05, H08, H14, H19 |
| **V2 (B-C)** | **EQUAL (B = C)** | `[0, +1, +1, 0]` | H02, H07, H13, H18 |
| **V3 (C-D)** | **HIGH (C > D)** | `[0, -1, 0, +1]` | H01, H04, H06, H07, H11, H14, H16, H18, H20 |
| **V3 (C-D)** | **LOW (C < D)** | **[1, 0, 1, -1] (H01, H08, H11, H18)** or **[0, 0, 0, -1] (H04)** | **Conflict: Unresolved** |
| **V3 (C-D)** | **EQUAL (C = D)** | `[0, 0, 0, +1]` | H05, H12, H18 |

---

## Unresolved Cases

- **V3 (C-D) LOW**: Conflicting rules from H01/H08/H11/H18 ([1,0,1,-1]) and H04 ([0,0,0,-1]). No definitive resolution.
- **V1 (A-B) EQUAL**: Supported by H02/H05/H12, but untested in other trajectories.
- **V2 (B-C) EQUAL**: Supported by H02/H07/H13/H18, but untested in some sources.
- **V3 (C-D) EQUAL**: Supported by H05/H12/H18, but untested in others.
- **V1 (A-B) LOW**: Supported by H02/H09/H10/H12/H13/H14/H19, but untested in some sources.

---

## Notes

- **Unobserved cases** (e.g., V1 HIGH, V2 LOW, V3 EQUAL/LOW) are **not guaranteed** to follow the above rules. Use only the **confirmed rules** for the observed comparison cases.
- **Negative levels** are clamped to 0 after applying the delta.
- **Conflicts** (e.g., V3 LOW) must be resolved with additional evidence. Assume the most frequently observed rule ([1,0,1,-1]) unless contradicted by new data.