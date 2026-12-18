---
name: state-prediction-tk03-h14
description: |
  Skill: Valve Delta Rules from Trajectory H14 with Reuse
---

### Skill: Valve Delta Rules from Trajectory H14

#### Purpose  
Apply tank level adjustments using predefined delta vectors for specific valve-comparison case pairs, delegating to a reusable core operation.

#### When to Use  
- When analyzing trajectory H14's valve behavior  
- When the comparison case (HIGH, EQUAL, LOW) between connected tanks is determined  

#### Inputs / Expected Context  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks  

#### Workflow  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **[reuse skill: valve-delta-vector-application | when: comparison case | provides: delta vector]**  

#### Verification  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

#### Constraints / Guardrails  
- Only supports tested cases (V1 LOW, V2 LOW, V3 LOW).  
- Unresolved cases (V1 EQUAL/HIGH, V2 EQUAL/HIGH, V3 HIGH) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

#### Output  
New tank levels [A, B, C, D] after applying the valve's delta vector.

#### Observations  
- The rules are derived from specific comparison cases in the trajectory.  
- All changes are applied simultaneously to all four tanks, even if only two are directly connected.  
- Negative deltas (e.g., -1) are clamped to zero if they would make a tank's level negative.  

#### Note  
This skill applies only to the cases explicitly tested in the trajectory. Other scenarios (e.g., V2's EQUAL case) remain untested and require further data.
