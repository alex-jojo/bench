---
name: state-prediction-tk03-h03
description: |
  Skill: Valve Delta Rules for Tank Level Adjustments with Reuse
---

### Skill: Valve Delta Rules for Tank Level Adjustments with Reuse

**Supported Rules:**  
1. **Valve V1 (A-B):**  
   - **Comparison Case: HIGH (A > B)** → Delta: `[+1, 0, 0, 0]`  
     *Example:* In trajectory H03, opening V1 when A > B increased A by 1 (e.g., [7,5,10,6] → [8,5,10,6]).  

2. **Valve V2 (B-C):**  
   - **Comparison Case: LOW (B < C)** → Delta: `[0, -1, +1, 0]`  
     *Example:* In trajectory H03, opening V2 when B < C decreased B by 1 and increased C by 1 (e.g., [8,6,10,6] → [7,5,11,6]).  

3. **Valve V3 (C-D):**  
   - **Comparison Case: HIGH (C > D)** → Delta: `[0, 0, -1, 0]`  
     *Example:* In trajectory H03, opening V3 when C > D decreased C by 1 (e.g., [11,5,10,6] → [11,5,9,6]).  

**Unresolved Cases:**  
- **Equal Comparisons (HIGH/EQUAL/LOW):**  
  - No examples in H03 provide evidence for rules when levels are equal.  
- **Other Comparison Cases for Valves:**  
  - **V1 in LOW (A < B)**: Delta unknown.  
  - **V2 in HIGH (B > C)**: Delta unknown.  
  - **V3 in LOW (C < D)**: Delta unknown.  

**Observations:**  
- The trajectory H03 confirms the rules for the specified cases but does not test edge scenarios (e.g., equal levels).  
- All changes are applied simultaneously to all four tanks, with non-connected tanks unchanged (delta = 0).  
- Tank levels are clamped to zero if negative.  

**Note:** This skill applies only to the rules derived from H03. Untested cases may behave differently.

## Workflow
[reuse skill: valve-delta-vector-application | when: valve opened | provides: delta vector application]

1. **Identify Valve**: Determine which valve (V1, V2, or V3) is activated.  
2. **Determine Comparison Case**:  
   - For V1 (A-B): Compare A and B  
   - For V2 (B-C): Compare B and C  
   - For V3 (C-D): Compare C and D  
   - Use HIGH if left > right, EQUAL if equal, LOW if left < right.  

## Verification  
- Confirm delta vector matches the valve and comparison case.  
- Validate that all four tanks are updated simultaneously.  
- Ensure levels do not drop below zero.  

## Constraints / Guardrails  
- Only supports the specified delta vectors for tested cases.  
- Unresolved comparison cases (e.g., V1 EQUAL) default to no change.  
- Assumes delta vectors apply universally to all tanks, even if not directly connected.  

## Output  
New tank levels [A, B, C, D] after applying the valve's delta vector.
