---
name: state-prediction-tk03-h16
description: |
  Skill: Valve Delta Rules and Applicability with Reused Delta Application
---

### Skill: Valve Delta Rules and Applicability

**Purpose**  
Determine valve-comparison case pairs and invoke the shared delta vector application logic for tank level adjustments.

**When to Use**  
- When analyzing valve operations with defined comparison cases (HIGH, EQUAL, LOW)  
- When the delta vector application is delegated to a shared skill  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, EQUAL, LOW) between the valve's connected tanks  

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **Invoke Shared Delta Application**:  
   ```text
   [reuse skill: valve-delta-vector-application | when: valve and comparison case | provides: delta vector application]
   ```  
4. **Verify Execution**: Confirm the delta vector is applied to all four tanks simultaneously.  

**Verification**  
- Confirm the reused skill's delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports tested delta vectors from the shared skill.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.  

**Notes**  
- **Valve V3 (C & D):** No data for **HIGH (C > D)**.  
- **Valve V2 (B & C):** No data for **LOW (B < C)**.  
- **Valve V1 (A & B):** No data for any comparison case.  
- Rules are derived from observed transitions in trajectory H16.  
- Untested cases (e.g., V3-HIGH, V2-LOW, V1-all) may behave differently.
