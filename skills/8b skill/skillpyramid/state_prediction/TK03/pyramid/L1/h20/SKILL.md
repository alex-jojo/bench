---
name: state-prediction-tk03-h20
description: |
  Skill: Valve Delta Patterns for Comparison Cases with Reuse
---

### Skill: Valve Delta Patterns for Comparison Cases

**Purpose**  
Determine and apply delta vectors for valve operations based on comparison cases between connected tanks. Delegates delta application to a reusable component.

**When to Use**  
- When analyzing valve operation effects on tank levels  
- When comparison cases (HIGH, EQUAL, LOW) between connected tanks need resolution  

**Inputs / Expected Context**  
- Current tank levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case (HIGH, EQUAL, LOW) between connected tanks  

**Workflow**  
1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  
3. **[reuse skill: valve-delta-vector-application | when: valve and comparison case | provides: delta vector and level updates]**  
4. **Verify Application**: Confirm delta vector matches the valve and comparison case.  

**Verification**  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

**Constraints / Guardrails**  
- Only supports tested delta vectors for V1 LOW, V3 EQUAL/LOW, and V2 HIGH.  
- Unresolved cases default to no change or require further data.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

**Output**  
New tank levels [A, B, C, D] after applying the valve's delta vector.
