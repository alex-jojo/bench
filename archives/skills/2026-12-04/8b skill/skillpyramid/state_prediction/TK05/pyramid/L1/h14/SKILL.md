---
name: state-prediction-tk05-h14
description: |
  Skill: Valve Action Patterns Based on Comparison
---

## Skill: Valve Action Patterns Based on Comparison

### Supported Rules
1. **V1 (A-B)**:  
   - **LOW (A < B)**:  
     - **A decreases by 1**  
     - **C increases by 1**  
     - **B and D remain unchanged**  
   *Applicability*: Observed in steps 1–3 and 5–6 of trajectory H14.  
   *Evidence*: Consistent pattern of A↓1, C↑1 when V1 is opened with A < B.

2. **V3 (C-D)**:  
   - **HIGH (C > D)**:  
     - **B decreases by 1**  
     - **D decreases by 1**  
     - **C and A remain unchanged**  
   *Applicability*: Observed in steps 4 and 7 of trajectory H14.  
   *Evidence*: Consistent pattern of B↓1, D↓1 when V3 is opened with C > D.

### Unresolved Cases
- **V1 (A-B)**:  
  - **EQUAL (A = B)** or **HIGH (A > B)**:  
    - No observed data to define changes.  
    - Could involve symmetric adjustments (e.g., A↑1, B↓1) or other patterns.  

- **V3 (C-D)**:  
  - **EQUAL (C = D)** or **LOW (C < D)**:  
    - No observed data to define changes.  
    - Could involve adjustments to C or D alone, or interactions with other tanks.  

### Notes
- **Trajectory H14** shows that V1 and V3 actions consistently alter non-connected tanks (e.g., V1 affects C, V3 affects B). This may imply indirect interactions or unmodeled rules.  
- **Untested Possibilities**:  
  - V1 might adjust B or D under other comparisons.  
  - V3 might affect A or C under other comparisons.  
- **Rule Limitations**: Current rules apply only to observed cases; extrapolation requires further evidence.  

## Workflow
[reuse skill: tank-comparison-adjustment | when: valve opens | provides: level adjustments based on comparison]  
1. **Determine Comparison**: Compare the levels of the valve's connected tanks (e.g., A-B for V1, C-D for V3).  
2. **Apply Valve-Specific Rules**:  
   - For **V1 (A-B)**:  
     - **LOW (A < B)**: A↓1, C↑1  
     - **EQUAL (A = B)** or **HIGH (A > B)**: Unresolved (see Unresolved Cases).  
   - For **V3 (C-D)**:  
     - **HIGH (C > D)**: B↓1, D↓1  
     - **EQUAL (C = D)** or **LOW (C < D)**: Unresolved (see Unresolved Cases).  
3. **Simultaneous Changes**: Adjust all affected tanks' levels at once.  
4. **Clamp to Zero**: If any tank's level drops below zero, set it to zero.  

## Verification
- Confirm that adjustments follow the specified valve rules and comparison logic.  
- Ensure tanks are clamped to zero if levels go negative.  

## Constraints / Guardrails
- Only the specified valve's rules are applied.  
- Other valves remain inactive.  
- No external factors affect the adjustment logic.  

## Output
- Updated levels of all tanks after the adjustment, with levels clamped to zero if necessary.
