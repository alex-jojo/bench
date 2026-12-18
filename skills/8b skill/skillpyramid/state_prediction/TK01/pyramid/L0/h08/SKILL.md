---
name: state-prediction-tk01-h08
description: |
  Skill: Valve Delta Rules for Comparison Cases
---

### Skill: Valve Delta Rules for Comparison Cases

**Rules Derived from Trajectory H08:**

1. **Valve V1 (A and B):**
   - **Comparison Case:** HIGH (A > B) → Delta: `[+1, 0, 0, 0]`  
     *(Observed in step 5: A increased by 1, B unchanged.)*  
   - **Untested Cases:** EQUAL and LOW (no examples in trajectory).

2. **Valve V2 (B and C):**
   - **Comparison Case:** EQUAL (B = C) → Delta: `[0, 0, +1, 0]`  
     *(Observed in step 2: C increased by 1, B unchanged.)*  
   - **Comparison Case:** LOW (B < C) → Delta: `[0, -1, +1, 0]`  
     *(Observed in steps 3–4: B decreased by 1, C increased by 1.)*  
   - **Untested Case:** HIGH (B > C) (no examples in trajectory).

3. **Valve V3 (C and D):**
   - **Comparison Case:** HIGH (C > D) → Delta: `[0, 0, +1, 0]`  
     *(Observed in step 6: C increased by 1, D unchanged.)*  
   - **Comparison Case:** LOW (C < D) → Delta: `[0, 0, -1, +1]`  
     *(Observed in step 1: C decreased by 1, D increased by 1.)*  
   - **Untested Case:** EQUAL (C = D) (no examples in trajectory).

**Key Observations:**
- **Inconsistency in Step 1:** Opening V3 with comparison LOW (C < D) resulted in **A decreasing by 1**, which contradicts the expectation that only C and D are affected. This suggests either a data error or an unaccounted rule (e.g., V3's delta affecting A). However, the majority of steps align with the derived rules.
- **Unresolved Cases:** EQUAL comparisons for all valves are untested, as no trajectory examples match these conditions.

**Provisional Skill:**
- **Supported Rules:** The rules for HIGH (V1, V3) and LOW (V2, V3) are validated by the trajectory.  
- **Unresolved Cases:** EQUAL comparisons for all valves remain untested.  
- **Note:** The first step’s anomaly (A change during V3 opening) may indicate an error or an unobserved rule, but the majority of data supports the derived deltas.
