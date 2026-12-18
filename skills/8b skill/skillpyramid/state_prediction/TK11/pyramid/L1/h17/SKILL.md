---
name: state-prediction-tk11-h17
description: |
  Skill using shared valve-delta-rules for delta vector retrieval and tank level prediction
---

### Skill: Valve Delta Rules and Applicability

**Purpose**  
Predicts tank level changes after valve operations using standardized delta vectors from shared rules.

**When to Use**  
- When applying valve operations with known comparison cases  
- When relying on pre-defined delta vectors for tank level adjustments  

**Inputs / Expected Context**  
- Current water levels [A, B, C, D]  
- Specified valve (V1, V2, or V3)  
- Comparison case between connected tanks (HIGH, LOW, EQUAL)  

**Workflow**  
1. **Identify Valve and Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
2. **Retrieve Delta Vector**:  
   [reuse skill: valve-delta-rules | when: valve comparison case | provides: delta vectors]  
3. **Apply Delta Vector**:  
   - Update all four tanks simultaneously:  
     `next_state[i] = max(0, before[i] + delta[i])`  
4. **Clamp Negative Values**:  
   - Ensure no tank level falls below zero.  

**Verification**  
- Confirm delta vector matches valve and comparison case  
- Ensure all four tanks are updated with the delta  
- Verify negative levels are clamped to zero  

**Constraints / Guardrails**  
- Only the specified valve is active; others remain unchanged  
- Deltas are fixed per valve/comparison case as defined in valve-delta-rules  
- Clamping to zero is enforced for negative values  

**Output**  
New water levels [A', B', C', D'] after applying the valve's delta vector
