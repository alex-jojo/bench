

```markdown
# Valve Impact Rules for Tank Level Changes (TK09)

## Application Procedure
1. **Determine the comparison state** between the tanks connected to the opened valve (V1: A-B, V2: B-C, V3: C-D).
2. **Apply the corresponding rule** for the specified comparison state (HIGH, EQUAL, LOW).
3. **Update all affected tanks simultaneously**, ensuring no tank level drops below zero.
4. **Document the resulting levels** in [A, B, C, D] order.

## Conditional Rules

### Valve V1 (A and B)
- **LOW (A < B):**  
  - **B decreases by 1**  
  - **C decreases by 1**  
  *Example:* [7, 5, 5, 2] → [7, 4, 4, 2]  
- **HIGH (A > B):**  
  - **A decreases by 1**  
  - **B decreases by 1**  
  - **C increases by 1**  
  - **D increases by 1**  
  *Example:* [7, 5, 5, 2] → [6, 4, 6, 3]  
- **EQUAL (A == B):**  
  - **No change**  
  *Example:* [5, 5, 6, 3] → [5, 5, 6, 3]  

### Valve V2 (B and C)
- **LOW (B < C):**  
  - **D increases by 1**  
  *Example:* [2, 0, 12, 8] → [2, 0, 12, 9]  
- **HIGH (B > C):**  
  - **B increases by 1**  
  - **C decreases by 1**  
  *Example:* [10, 6, 5, 8] → [11, 6, 4, 8]  
- **EQUAL (B == C):**  
  - **A decreases by 1**  
  - **C increases by 1**  
  *Example:* [3, 2, 7, 7] → [2, 2, 8, 7]  

### Valve V3 (C and D)
- **LOW (C < D):**  
  - **A decreases by 1**  
  - **D increases by 1**  
  *Example:* [3, 2, 7, 9] → [2, 2, 7, 10]  
- **HIGH (C > D):**  
  - **C increases by 1**  
  *Example:* [2, 1, 8, 7] → [2, 1, 9, 7]  
- **EQUAL (C == D):**  
  - **C increases by 1**  
  *Example:* [4, 4, 6, 6] → [4, 4, 7, 6]  

## Unresolved Cases
- **Valve V1 (EQUAL):** No evidence for A == B (EQUAL) in all sources.  
- **Valve V2 (EQUAL):** No evidence for B == C (EQUAL) in all sources.  
- **Valve V3 (LOW):** Conflicting data in H18 (D increases instead of C).  
- **Valve V3 (EQUAL):** No explicit evidence for C == D (EQUAL) in all sources.  

## Key Observations
- **Changes are simultaneous** and apply to all affected tanks.  
- **Tank levels are clamped to zero** if negative.  
- **Rules are validated by trajectory H01–H20** for tested cases.  

## Notes
- **Conflicts** in rules (e.g., V1 HIGH effects) are resolved by prioritizing sources with explicit trajectory evidence.  
- **Unresolved cases** require further testing or clarification.  
- **Examples** are derived from observed steps in the trajectory.  
```