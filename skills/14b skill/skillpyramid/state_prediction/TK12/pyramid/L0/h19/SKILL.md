---
name: state-prediction-tk12-h19
description: |
  Skill: Valve Action and Water Level Changes
---

### Skill: Valve Action and Water Level Changes

**Supported Rules:**

1. **V1 (A-B) when A < B (LOW):**  
   - **Delta:** `[ -1, 0, +1, 0 ]`  
   - **Observation:** Steps 2 and 5 show consistent changes: A decreases by 1, C increases by 1, B and D unchanged.  
   - **Applicability:** Confirmed by trajectory H19 steps 2, 5, and 6 (clamped to zero for A in step 6).  

2. **V2 (B-C) when B < C (LOW):**  
   - **Delta:** `[ 0, 0, +1, -1 ]`  
   - **Observation:** Step 3 and 7 show B unchanged, C increases by 1, D decreases by 1.  
   - **Applicability:** Confirmed by trajectory H19 steps 3 and 7.  

3. **V3 (C-D) when C > D (HIGH):**  
   - **Delta:** `[ 0, +1, -1, 0 ]`  
   - **Observation:** Step 1 shows B increases by 1, C decreases by 1, others unchanged.  
   - **Unresolved Case:** Step 4 (before `[1,7,7,3]`, valve V3, after `[1,7,7,3]`) contradicts this rule. Applying `[0, +1, -1, 0]` would yield `[1,8,6,3]`, but the recorded after state is unchanged. This may indicate a data inconsistency or an untested condition (e.g., D=3 being a boundary case).  

**Unresolved Cases:**  
- **V3 (HIGH) in step 4:** The observed no-change result does not align with the derived rule. This could reflect a data error, a missing rule variant, or a scenario where the delta vector is context-dependent (e.g., D=3 triggers a different behavior).  

**Conclusion:**  
The rules for V1 (LOW) and V2 (LOW) are strongly supported by the trajectory. V3 (HIGH) shows a conflict in step 4, requiring further investigation. For now, apply the derived deltas for V1 and V2, and treat V3 (HIGH) with caution, noting the discrepancy.  

**Cited Trajectory IDs:**  
- H19 (steps 1–7) for all observations.
