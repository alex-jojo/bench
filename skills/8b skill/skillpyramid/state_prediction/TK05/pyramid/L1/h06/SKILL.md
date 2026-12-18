---
name: state-prediction-tk05-h06
description: |
  Skill: Valve Delta Rules with Reuse of Standardized Comparison Logic
---

### Skill: Valve Delta Rules with Reuse of Standardized Comparison Logic

**Purpose**  
Applies standardized delta vectors for valve actions based on tank comparisons, delegating delta logic to a shared skill.

**When to Use**  
When a valve (V1, V2, or V3) is activated and the comparison between its connected tanks determines the delta vector.

**Inputs / Expected Context**  
- Current water levels in [A, B, C, D] order  
- Valve action (V1, V2, or V3)  
- Comparison result (HIGH, EQUAL, or LOW) between the valve's connected tanks  

**Workflow**  
1. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (e.g., A vs B for V1).  
2. **Delegate to Shared Logic**: Use the standardized delta vector logic from the shared skill `valve-delta-rule-comparison-cases` based on the valve and comparison case.  
3. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.  

**Verification**  
- Confirm deltas match observed examples (e.g., V1 LOW reduces A by 1 and increases C by 1).  
- Ensure levels are clamped to ≥0 after updates.  

**Constraints / Guardrails**  
- **Unresolved Cases**: Rules for V1 EQUAL/HIGH, V2 EQUAL/HIGH, and V3 EQUAL/HIGH are untested and may vary.  
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.  
- **Clamping**: Negative results are set to 0.  

**Reuse**  
[reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case determined | provides: standardized delta vector logic]  

## Output  
Updated water levels in [A, B, C, D] order after applying the valve's delta vector.
