---
name: state-prediction-tk12-h02
description: |
  Skill: Valve Effects Based on Tank Comparisons with Reused Adjustment Logic
---

### Skill: Valve Effects Based on Tank Comparisons  
**Rules Supported by Observations:**  
- **V1 (A and B):** Compare A and B. Adjust A based on comparison (HIGH: decrease, EQUAL: no change, LOW: increase).  
- **V2 (B and C):** Compare B and C. Adjust B based on comparison (HIGH: decrease, EQUAL: no change, LOW: increase).  
- **V3 (C and D):** Compare C and D. Adjust C based on comparison (HIGH: decrease, EQUAL: no change, LOW: increase).  

**Unresolved Cases:**  
- For **V1**, when A < B (LOW), the effect is determined by the reused adjustment logic.  
- For **V2**, when B ≤ C (EQUAL or LOW), the effect is determined by the reused adjustment logic.  
- For **V3**, when C ≥ D (HIGH or EQUAL), the effect is determined by the reused adjustment logic.  

**Applicability:**  
These rules apply to all comparison cases using the shared adjustment logic from `adjust-left-tank-by-comparison`.  

**Citations:**  
- Trajectory **H02** demonstrates V1, V2, and V3 effects for HIGH/EQUAL, HIGH, and LOW comparisons, respectively.  
- The shared adjustment logic is reused from `adjust-left-tank-by-comparison` for consistency.  

```text
[reuse skill: adjust-left-tank-by-comparison | when: valve is opened | provides: tank adjustment based on comparison]
```  

**Workflow**  
1. **Identify the valve** (V1, V2, or V3) to be opened.  
2. **Determine the connected pair** of tanks (A-B for V1, B-C for V2, C-D for V3).  
3. **Compare the left and right tanks** (e.g., A-B for V1).  
   - HIGH: Left > Right  
   - EQUAL: Left == Right  
   - LOW: Left < Right  
4. **Trigger the adjustment logic** for the left tank using the shared skill.  
5. **Clamp tank levels** to ≥0 if negative.  
6. **Leave the right tank unchanged**.  

**Verification**  
- Confirm the left tank is adjusted by ±1 based on the comparison.  
- Ensure the right tank remains unchanged.  
- Validate levels are clamped to ≥0.  

**Constraints / Guardrails**  
- Only the left tank of the connected pair is adjusted.  
- The right tank remains unchanged.  
- No cascading effects beyond the connected pair.  
- Levels cannot drop below zero.  

**Output**  
- Updated levels of the four tanks in [A, B, C, D] order after adjustment.
