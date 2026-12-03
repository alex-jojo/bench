---
name: state-prediction-tk10-h04
description: |
  Skill: Valve Effect Inference from Trajectory H04 with Tank Comparison Adjustment
---

### Skill: Valve Effect Inference from Trajectory H04

**Supported Rules:**  
This skill applies tank comparison adjustment rules from `tank-comparison-adjustment` to infer valve effects based on trajectory H04's observed patterns. Adjustments follow the shared logic for V1, V2, V3, with specific validation against trajectory H04's sequence.

**When to Use**  
When analyzing valve operations in trajectory H04, use this skill to apply standardized comparison adjustments while validating against observed examples.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Determine Comparison**: Compare the two tanks connected by the valve using [reuse skill: tank-comparison-adjustment | when: valve operation | provides: tank level adjustment].  
2. **Validate Against Trajectory**: Confirm adjustments align with trajectory H04's observed cases (e.g., V1's HIGH case increases A by 1, as in Step 5).  
3. **Simultaneous Changes**: Apply all adjustments at once, clamping levels below zero to zero.  

**Verification**  
- Confirm comparisons match observed tank levels.  
- Validate adjustments align with trajectory H04's rules (e.g., V1's LOW case decreases B by 1, as in Step 2).  
- Ensure clamping prevents negative levels.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments follow the shared skill's rules, with trajectory-specific validation.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment, validated against trajectory H04's patterns.
