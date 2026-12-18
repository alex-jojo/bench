---
name: state-prediction-tk09-h20
description: |
  Skill: Valve Delta Rules and Comparison Cases
---

### Skill: Valve Delta Rules and Comparison Cases

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison HIGH (A > B):** Delta vector `[-1, 0, +1, +1]` (from step 4).  
     *Note: Step 8 shows inconsistency, but the most consistent rule is applied here.*
   - **Comparison LOW (B > A):** No observed data.

2. **Valve V2 (B-C):**
   - **Comparison LOW (B < C):** Delta vector `[0, 0, 0, +1]` (steps 3 and 5).  
     *This rule consistently increases D when B < C.*

3. **Valve V3 (C-D):**
   - **Comparison EQUAL (C = D):** Delta vector `[-1, -1, +1, 0]` (steps 1 and 6).  
   - **Comparison HIGH (C > D):** Delta vector `[0, 0, +1, 0]` (steps 2 and 7).  
   - **Comparison LOW (D > C):** No observed data.

**Unresolved Cases:**
- **Valve V1's LOW comparison:** No data to infer rules.  
- **Valve V2's EQUAL or HIGH comparisons:** No data.  
- **Valve V3's LOW comparison:** No data.  

**Observations:**
- The trajectory demonstrates that opening a valve affects all four tanks simultaneously, with deltas dependent on the comparison case and valve.  
- Inconsistent delta vectors for **Valve V1** (e.g., step 4 vs. step 8) suggest potential ambiguities or errors in the data, but the primary rule for HIGH comparison is prioritized.  
- The final state `[6,0,11,9]` does not match the goal `[6,0,9,11]`, indicating the episode failed despite valid steps.  

**Caveats:**
- Rules are derived from observed cases; untested scenarios (e.g., V1 LOW, V2 EQUAL) remain unresolved.  
- The delta for **Valve V1** during HIGH comparison may vary, but `[0,-1,+1,+1]` is the most consistent rule.  

This skill enables prediction of tank levels for known valve-comparison pairs but requires further validation for untested cases.
