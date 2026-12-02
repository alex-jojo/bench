---
name: valve-comparison-adjustment-pattern
description: |
  Abstract skill for predicting tank level changes based on valve-triggered comparisons between connected tanks.
---

### Skill: Valve-Driven Tank Adjustment via Comparative Analysis

**Purpose**  
Predict how opening a valve affects four interconnected tanks by applying comparison-based adjustments to connected tanks and propagating changes to all tanks simultaneously.

**When to Use**  
- When a valve (V1, V2, or V3) is opened, and its connected tanks (A-B, B-C, or C-D) are compared to determine the adjustment rule.  
- When tank levels must be clamped to zero if negative after adjustments.  

**Inputs / Expected Context**  
- Current water levels in tanks A, B, C, D (in [A, B, C, D] order).  
- The valve to open (V1, V2, or V3).  
- The comparison outcome between the connected tanks (HIGH, EQUAL, or LOW).  

**Workflow**  
1. **Compare connected tanks** (e.g., A-B for V1, B-C for V2, C-D for V3).  
2. **Apply valve-specific adjustment rules** based on the comparison:  
   - For **HIGH**: Adjust the left tank down, right tank unchanged.  
   - For **EQUAL**: Adjust the left tank up, right tank unchanged.  
   - For **LOW**: Adjust the left tank up, right tank unchanged.  
3. **Simultaneously update all four tanks** with the adjustments.  
4. **Clamp tank levels to zero** if any level drops below zero.  

**Verification**  
- Confirm the comparison outcome matches the adjustment rule.  
- Validate that all tanks are updated simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Adjustments are deterministic and depend only on the comparison outcome.  
- No direct interaction between non-connected tanks (e.g., V1 does not affect C or D).  
- Unobserved comparisons (e.g., V1's HIGH case) are not supported by evidence.  

**Output**  
- Updated water levels in tanks A, B, C, D after applying the valve's comparison-based adjustments.
