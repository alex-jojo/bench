---
name: state-prediction-tk02-h20
description: |
  Skill: Valve Rule Inference from Trajectory H20 with shared delta reuse
---

### Skill: Valve Rule Inference from Trajectory H20

**Supported Rules:**
1. **Valve V1 (A-B):**
   - **Comparison Case: EQUAL** (A = B) → Δ = [1, 0, 0, -1]  
     *Example:* Initial [5,5,2,3] → [6,5,2,2] (A↑1, D↓1).
2. **Valve V2 (B-C):**
   - **Comparison Case: HIGH** (B > C) → Δ = [-1, 0, 0, 0]  
     *Example:* [6,5,2,2] → [5,5,2,2] (A↓1).

**Unresolved Cases:**
- **V1:** LOW (A < B) now handled via [reuse skill: valve-low-delta-v1-v2-v3 | when: V1 LOW | provides: +1,0,0,0]
- **V2:** LOW (B < C) now handled via [reuse skill: valve-low-delta-v1-v2-v3 | when: V2 LOW | provides: -1,+1,0,+1]
- **V3 (C-D):** All cases now handled via [reuse skill: valve-low-delta-v1-v2-v3 | when: V3 LOW | provides: -1,0,-1,0]

**Observations:**
- The trajectory confirms that **V1** and **V2** have deterministic deltas for specific comparison cases. Other cases now leverage shared delta patterns from valve-low-delta-v1-v2-v3.
- The goal [0,5,1,3] was not achieved, but this does not invalidate the inferred rules. The budget (8 steps) was fully consumed, suggesting the task may require additional steps or different valve sequences.

**Note:** This skill applies only to the rules explicitly validated by the trajectory. Unresolved cases now use shared delta patterns from valve-low-delta-v1-v2-v3.
