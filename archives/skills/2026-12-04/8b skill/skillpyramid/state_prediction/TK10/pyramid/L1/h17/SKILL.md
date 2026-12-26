---
name: state-prediction-tk10-h17
description: |
  Apply valve-specific adjustments using shared tank-comparison-adjustment logic
---

### Skill: Valve Effect Rules Based on Tank Comparisons

**Purpose**  
Apply valve-specific adjustments to tank levels using the shared tank-comparison-adjustment logic for consistent comparison and adjustment handling.

**When to Use**  
When a valve is opened, determine the comparison type (HIGH/EQUAL/LOW) between its connected tanks and apply the corresponding adjustment rules via the shared skill.

**Inputs / Expected Context**  
- Current levels of the four tanks in [A, B, C, D] order.  
- The valve being opened (V1, V2, or V3).  

**Workflow**  
1. **Identify Valve and Tanks**: Determine which valve is being opened and its connected tanks (V1: A-B, V2: B-C, V3: C-D).  
2. **Delegate to Shared Skill**:  
   ```text
   [reuse skill: tank-comparison-adjustment | when: valve opened | provides: tank level adjustments]
   ```  
3. **Apply Adjustments**: Use the shared skill's output to update all four tank levels simultaneously. Clamp levels below zero to zero.  

**Verification**  
- Confirm the comparison type matches the observed tank levels.  
- Validate that adjustments align with the valve's rules for the comparison.  
- Ensure all changes are applied simultaneously and clamped to zero if necessary.  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged.  
- Adjustments are limited to -1, 0, or +1 per tank.  
- Clamping to zero prevents negative levels.  

**Output**  
- Updated levels of all four tanks after applying the valve's adjustment.  

**Unresolved Cases**  
- The fifth step (V2 opened with B=8 > C=7 → B↓1) shows unexpected changes in A and D. This may indicate an error in the trajectory or an untested rule (e.g., A increases by 1 when B > C). However, the evidence rules out any changes to A or D based on the valve's assigned tanks.  

**Evidence**  
- Trajectory H17 confirms the rules for V1, V2, and V3 in the first four steps.  
- The fifth step's outcome (A↑1, D↓1) remains unexplained, suggesting alternative explanations (e.g., external factors or incorrect data).  

**Conclusion**  
The rules are consistent with the observed data, but the fifth step introduces ambiguity. Future tests should verify whether additional tank interactions exist or if the trajectory contains errors.
