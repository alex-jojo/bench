---
name: state-prediction-tk12-h05
description: |
  Skill: Valve Effects Based on Comparison with Reused Adjustment Logic
---

## Skill: Valve Effects Based on Comparison

### Supported Rules
- **Valve V1 (A and B):**  
  [reuse skill: adjust-left-tank-by-comparison | when: V1 is opened | provides: adjustment based on A-B comparison]  
- **Valve V3 (C and D):**  
  [reuse skill: adjust-left-tank-by-comparison | when: V3 is opened | provides: adjustment based on C-D comparison]  

### Unresolved Cases
- **Valve V2 (B and C):** No observations in the trajectory. Effects for all comparisons are untested.

### Notes
- The rules apply only to the observed comparisons. Other scenarios (e.g., LOW) may behave differently. 
- The trajectory H05 demonstrates that opening a valve changes only the connected tanks, with no cascading effects beyond the immediate pair. 
- The skill assumes that all changes occur simultaneously and that levels cannot drop below zero.

## Inputs / Expected Context
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve (V1, V2, or V3) to be opened.  
- The comparison result (HIGH, EQUAL, LOW) between the connected tanks.  

## Workflow
1. **Identify the valve to open** (V1, V2, or V3).  
2. **Compare the connected tanks** (e.g., A-B for V1, C-D for V3).  
3. **Trigger the adjustment logic** via [reuse skill: adjust-left-tank-by-comparison | when: valve is opened | provides: tank adjustment] based on the comparison result.  
4. **Clamp tank levels** to ≥0 if negative.  
5. **Leave the right tank unchanged** for all cases.  

## Verification
- Confirm the left tank of the connected pair is adjusted by ±1 based on the comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

## Constraints / Guardrails
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

## Output
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
