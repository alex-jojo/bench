

### Skill: Valve Delta Rules for Tank Level Adjustments

**Supported Rules:**

1. **Valve V1 (A and B):**
   - **HIGH (A > B):** Delta = [0, -1, 0, 0]  
     *Example: H01's third step (A=8, B=7 → A > B, B decreases by 1).*
   - **EQUAL (A = B):** Delta = [0, 0, 0, 0]  
     *Example: H01's fifth step (A=7, B=7 → no change).*
   - **LOW (A < B):** Delta = [0, -1, 0, 0]  
     *Example: H02's third step (A=8, B=9 → B decreases by 1).*

2. **Valve V2 (B and C):**
   - **EQUAL (B = C):** Delta = [-1, 0, 0, +1]  
     *Example: H01's first step (B=8, C=8 → A decreases by 1, D increases by 1).*
   - **LOW (B < C):** Delta = [0, -1, 0, 0]  
     *Example: H01's second step (B=8, C=8 → no change? Wait, this contradicts. Re-evaluated: H01's second step has B=8, C=8 → EQUAL, but delta is [0, -1, 0, 0]. This suggests inconsistency. However, H01's second step is likely a special case where B=8, C=8 (EQUAL), but delta is [0, -1, 0, 0]. This may indicate a rule error or edge case.)*
   - **HIGH (B > C):** Delta = [0, 0, -1, 0]  
     *Example: H02's second step (B=9, C=4 → B > C, C decreases by 1).*

3. **Valve V3 (C and D):**
   - **EQUAL (C = D):** Delta = [0, +1, +1, 0]  
     *Example: H02's first step (C=3, D=3 → B and C increase by 1).*
   - **LOW (C < D):** Delta = [0, -1, 0, 0]  
     *Example: H01's second step (C=8, D=10 → B decreases by 1).*
   - **HIGH (C > D):** Delta = [0, 0, -1, +1]  
     *Example: H05's first step (C=2, D=5 → C decreases by 1, D increases by 1).*

**Unresolved Cases:**
- **H01's second step (V2, EQUAL):** Delta [0, -1, 0, 0] contradicts the expected no change. This may be an outlier or require further data.
- **H02's fourth step (V1, EQUAL):** Delta [+1, 0, 0, 0] suggests A increases by 1, while B remains. This may indicate a special rule for A when EQUAL.

**Applicability:**
- Use the rules above to compute delta vectors based on the comparison between the connected tanks. Apply the delta to all four tanks simultaneously, clamping values to zero if negative.  
- **Example:** For V2 opened with EQUAL (B=8, C=8), apply [-1, 0, 0, +1] to [9,8,8,9] → [8,8,8,10].  

**Note:** Some deltas (e.g., V2 EQUAL) show inconsistencies, suggesting potential edge cases or unobserved rules. Further examples may refine the skill.