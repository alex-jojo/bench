---
name: state-prediction-tk09-h14
description: |
  Skill: Valve Action Effects Based on Tank Comparisons with Reuse
---

### Skill: Valve Action Effects Based on Tank Comparisons with Reuse

**Observed Rules from Trajectory H14:**
1. **V1 (A-B):**  
   - When **A < B (LOW)**: Decrease B by 1.  
     *Example:* `[3,8,6,2]` → `[3,7,6,2]` (B reduces from 8→7).  
   - **Unresolved:** Effects for A=B (EQUAL) or A>B (HIGH) are untested.

2. **V2 (B-C):**  
   - When **B > C (HIGH)**: Increase B by 1, decrease C by 1.  
     *Example:* `[3,6,5,2]` → `[3,7,4,3]` (B increases from 6→7, C decreases from 5→4).  
   - **Unresolved:** Effects for B=C (EQUAL) or B < C (LOW) are untested.

3. **V3 (C-D):**  
   - When **C > D (HIGH)**: Increase C by 1.  
     *Example:* `[3,8,6,2]` → `[3,8,7,2]` (C increases from 6→7).  
   - **Unresolved:** Effects for C=D (EQUAL) or C < D (LOW) are untested.

**Applicability:**  
- The observed rules apply to the comparison states seen in H14.  
- Other comparison states (EQUAL, LOW for V1/V2/V3) remain untested and require further evidence.  

**Workflow with Reuse:**
1. [reuse skill: valve-comparison-effect-determination | when: valve action triggered | provides: updated water levels]
2. Define H14-specific effect rules for the opened valve and comparison state:
   - V1: LOW → B-1
   - V2: HIGH → B+1, C-1
   - V3: HIGH → C+1
3. Pass current water levels [A, B, C, D], specific valve (V1/V2/V3), and the above rules to the shared skill.
4. Retrieve updated water levels from the shared skill's output.
5. Validate results against observed rules where applicable.

**Verification with Reuse:**
- Confirm the shared skill correctly identifies the valve's assigned tanks and comparison state.
- Validate the shared skill's output matches expected changes for tested cases (e.g., V1 LOW, V2 HIGH, V3 HIGH) using H14-specific rules.
- Ensure unresolved cases are explicitly noted as untested.

**Constraints / Guardrails:**
- Only the predefined effect rules from H14 are used in this skill.
- Unresolved cases must not be assumed to follow patterns outside the observed rules.
- The shared skill must be called with exact H14-specific rules for each valve/comparison state.
