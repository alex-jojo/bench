---
name: valve-rule-inference
description: |
  Skill: Valve Rule Inference for Tank Level Changes with Reused Delta Logic
---

### Skill: Valve Rule Inference for Tank Level Changes

**Supported Rules:**  
- **Valve V1 (A-B comparison):**  
  - **HIGH (A > B):** Δ = [-1, +1, 0, +1]  
    *Example:* Initial [5,2,2,10] → [4,3,2,11] (A↓1, B↑1, D↑1).  
- **Valve V2 (B-C comparison):**  
  - **LOW (B < C):** Δ = [+1, 0, +1, 0]  
    *Example:* Initial [4,1,4,13] → [5,1,5,13] (A↑1, C↑1).  
- **Valve V3 (C-D comparison):**  
  - **LOW (C < D):** Δ = [0, -1, +1, +1]  
    *Example:* Initial [4,2,3,12] → [4,1,4,13] (B↓1, C↑1, D↑1).  

**Key Observations:**  
- All deltas are applied **simultaneously** to all four tanks, regardless of valve connectivity.  
- Comparison is always between **left tank** (A/B/C) and **right tank** (B/C/D) before the valve opens.  
- Delta vectors are now standardized via [reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: consistent delta vectors].  

**Note:** This skill delegates delta logic to the shared skill, ensuring consistency across all comparison cases.  

# Workflow
1. **Determine Comparison Case**: Compare the left and right tanks connected to the valve (e.g., A vs B for V1).  
2. **Select Delta Vector**: Use [reuse skill: valve-delta-rule-comparison-cases | when: valve action and comparison case | provides: consistent delta vectors].  
3. **Apply Delta**: Update all four tanks simultaneously using `max(0, before[i] + delta[i])`.  

## Verification
- Confirm deltas match observed examples (e.g., V1 LOW reduces A by 1 and increases C by 1).  
- Ensure levels are clamped to ≥0 after updates.  

## Constraints / Guardrails
- **Previously Unresolved Cases**: Now fully covered by shared delta logic.  
- **Consistency**: Deltas apply to all four tanks regardless of valve connectivity.  
- **Clamping**: Negative results are set to 0.  

## Output
Updated water levels in [A, B, C, D] order after applying the valve's delta vector.
