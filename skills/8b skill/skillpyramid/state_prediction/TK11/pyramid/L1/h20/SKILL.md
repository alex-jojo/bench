---
name: state-prediction-tk11-h20
description: |
  Infers valve rules from trajectory observations and delegates delta application to standardized rules
---

### Skill: Valve Rule Inference from Trajectory Observations

**Purpose**  
Identifies valve operations and comparison cases from trajectory data, then delegates delta application to standardized rules.

**When to Use**  
- When inferring valve rules from observed trajectory steps  
- When determining which valve and comparison case to apply  

**Inputs / Expected Context**  
- Trajectory data showing water level changes and valve activations  
- Predefined comparison cases (HIGH, LOW, EQUAL) between connected tanks  

**Workflow**  
1. **Analyze Trajectory Steps**:  
   - Track water level changes and valve activations in the trajectory  
   - Identify which valve (V1, V2, or V3) was opened and when  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B levels before the valve opened  
   - For V2 (B-C): Compare B and C levels before the valve opened  
   - For V3 (C-D): Compare C and D levels before the valve opened  
   - Use HIGH, LOW, or EQUAL based on which side was higher/lower  
3. **Delegate Delta Application**:  
   [reuse skill: valve-delta-rules | when: valve and comparison case determined | provides: delta rule application]  
   - Pass the identified valve and comparison case to the delta rules skill  
4. **Record Validated Rules**:  
   - Document confirmed delta patterns (e.g., V1's HIGH case in steps 3–4)  
   - Note unresolved cases (e.g., V2's HIGH) that lack sufficient evidence  

**Verification**  
- Confirm trajectory steps align with inferred valve operations  
- Ensure comparison cases match pre-valve tank levels  
- Validate that delta rules skill is called with correct parameters  

**Constraints / Guardrails**  
- Only valves explicitly observed in the trajectory are considered  
- Unresolved cases cannot be generalized beyond the provided evidence  
- Must ensure comparison cases are determined from pre-operation states  

**Output**  
- List of validated valve rules with comparison cases  
- Note of unresolved cases requiring further trajectory data  
- Reference to delta rules skill for delta vector application
