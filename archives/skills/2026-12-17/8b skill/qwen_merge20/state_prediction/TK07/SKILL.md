

# Valve Delta Rules for Tank Level Adjustments (TK07)

## Application Procedure
1. **Identify the valve**: Determine which of V1, V2, or V3 is activated.
2. **Compare connected tanks**:
   - For V1 (A-B): Compare A and B.
   - For V2 (B-C): Compare B and C.
   - For V3 (C-D): Compare C and D.
   - Use **HIGH** (left > right), **EQUAL**, or **LOW** (left < right).
3. **Retrieve delta vector**:
   - Use the rule table below for the valve and comparison case.
   - If no rule exists for the case, mark as unresolved.
4. **Apply delta**:
   - Update all four tanks (A, B, C, D) using the delta vector.
   - Clamp any tank to **0** if the result is negative.
5. **Record new state**.

---

## Conditional Rules

### **Valve V1 (A-B)**
- **HIGH (A > B)**: Δ = **[0, -1, +1, 0]**  
  *(Example: A=8, B=6 → B↓1, C↑1)*
- **LOW (A < B)**: Δ = **[0, -1, 0, 0]**  
  *(Example: A=6, B=8 → B↓1)*
- **EQUAL (A = B)**: **Unresolved** (no observed case).  
  *Speculative: Δ = [0, 0, 0, 0] or [0, +1, -1, 0].*

### **Valve V2 (B-C)**
- **HIGH (B > C)**: Δ = **[0, 0, -1, 0]**  
  *(Example: B=9, C=8 → C↓1)*
- **LOW (B < C)**: Δ = **[-1, +1, -1, 0]**  
  *(Example: B=6, C=8 → A↓1, B↑1, C↓1)*
- **EQUAL (B = C)**: Δ = **[-1, 0, 0, +1]**  
  *(Example: B=7, C=7 → A↓1, D↑1)*

### **Valve V3 (C-D)**
- **HIGH (C > D)**: Δ = **[+1, -1, +1, 0]**  
  *(Example: C=9, D=8 → A↑1, B↓1, C↑1)*
- **LOW (C < D)**: Δ = **[0, -1, 0, 0]**  
  *(Example: C=7, D=8 → B↓1)*
- **EQUAL (C = D)**: Δ = **[0, +1, +1, 0]**  
  *(Example: C=8, D=8 → B↑1, C↑1)*

---

## Unresolved Cases
1. **V1 EQUAL (A = B)**: No observed data.  
   *Possible deltas: [0, 0, 0, 0] or [0, +1, -1, 0].*
2. **V2 HIGH (B > C)**: Conflicting evidence.  
   *H04: Δ = [0, 0, -1, 0]; H09: Δ = [0, 0, -1, 0].*
3. **V3 HIGH (C > D)**: Conflicting evidence.  
   *H04: Δ = [+1, -1, +1, 0]; H10: Δ = [1, -1, +1, 0].*
4. **V3 LOW (C < D)**: Conflicting evidence.  
   *H03: Δ = [0, -1, -1, 0]; H04: Δ = [0, -1, 0, 0].*

---

## Key Observations
- **Delta vectors apply to all four tanks** (A, B, C, D) simultaneously, even if the valve connects only two.
- **D tank** is affected by V2 (EQUAL) and V3 (LOW/HIGH), suggesting special rules for D.
- **Clamping**: If a tank's level drops below zero after applying Δ, it is set to zero.
- **Trajectory success** confirms rules for observed cases but does not validate untested scenarios.

---

## Notes
- **Conflicts**: For unresolved cases, apply the most frequently observed delta or treat as untested.
- **Special Cases**: D tank behavior may require additional rules (e.g., V2 EQUAL increases D).
- **Clamping**: Always ensure final levels are non-negative.

This skill applies to the observed cases and rules derived from the trajectory. Untested scenarios should be validated with additional data.