---
name: state-prediction-tk11-h07
description: |
  Skill: Valve Delta Rules from Trajectory H07 (reusing shared delta rules)
---

### Skill: Valve Delta Rules from Trajectory H07

**Purpose**  
Applies standardized delta vectors for predicting tank level changes after opening valves V1, V2, or V3, based on comparison cases between connected tanks. This skill delegates delta logic to the shared `valve-delta-rules` skill for consistency and reusability.

**When to Use**  
- When applying fixed delta vectors for valve operations in trajectory H07  
- When comparison cases (HIGH, LOW, EQUAL) between connected tanks are known  

**Inputs / Expected Context**  
- Valve identifier (V1, V2, or V3)  
- Comparison case between connected tanks (HIGH, LOW, EQUAL)  
- Current water levels [A, B, C, D]  

**Workflow**  
1. **Identify Valve and Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
2. **Retrieve Delta Vector**:  
   [reuse skill: valve-delta-rules | when: valve comparison case | provides: delta vector for tanks]  
3. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `next_state[i] = max(0, before[i] + delta[i])`  
4. **Clamp Negative Values**:  
   - Ensure no tank level falls below zero.  

**Verification**  
- Confirm delta vector matches valve and comparison case via shared rules  
- Ensure all four tanks are updated with the delta  
- Verify negative levels are clamped to zero  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged  
- Deltas are resolved via shared rules for full coverage  
- Clamping to zero is enforced for negative values  

**Output**  
New water levels [A', B', C', D'] after applying the valve's delta vector  

**Note**  
This skill delegates to `valve-delta-rules` for complete coverage of all comparison cases. Unresolved scenarios in prior versions are now handled via the shared skill's comprehensive rules.
