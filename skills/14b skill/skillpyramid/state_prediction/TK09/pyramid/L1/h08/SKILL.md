---
name: state-prediction-tk09-h08
description: |
  Provisional Skill for Valve Actions with Shared Logic
---

### Provisional Skill for Valve Actions

**Observed Rules from Trajectory H08:**
1. **V1 (A-B comparison):**  
   - When **A > B (HIGH)**, the changes are:  
     - **B decreases by 1**, **C increases by 1**, **D increases by 1**.  
     - *Evidence:* Steps 1, 3, 5 (e.g., `[7,5,5,2]` → `[7,4,6,3]`).  

2. **V3 (C-D comparison):**  
   - When **C > D (HIGH)**, the changes are:  
     - **C increases by 1**, **D remains unchanged**.  
     - *Evidence:* Step 2 (e.g., `[7,4,6,3]` → `[7,4,7,3]`).  

3. **V2 (B-C comparison):**  
   - When **B < C (LOW)**, the changes are:  
     - **D increases by 1**, **other tanks remain unchanged**.  
     - *Evidence:* Steps 4, 6, 7 (e.g., `[7,3,8,4]` → `[7,3,8,5]`).  

**Unresolved Cases:**  
- **V1** when **A = B** or **A < B** (no trajectory data).  
- **V2** when **B > C** or **B = C** (no trajectory data).  
- **V3** when **C = D** or **C < D** (no trajectory data).  

**Applicability:**  
The above rules apply to the observed comparison states in the trajectory. Untested cases (e.g., EQUAL or reverse comparisons) are not ruled out but remain unverified.  

**Example:**  
If `A > B` and `V1` is opened, apply `B-1, C+1, D+1`. If `B < C` and `V2` is opened, apply `D+1`.  

**Note:** A single trajectory cannot establish universal rules; these are provisional based on H08.

## Workflow
1. Identify the valve to open (V1, V2, or V3).
2. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: tank level changes based on comparison]
3. Apply the resulting changes to the tanks, ensuring negative levels are clamped to 0.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)

## Verification
- Confirm the correct tanks were compared for the opened valve
- Validate the comparison result (LOW/EQUAL/HIGH) matches the tank levels
- Ensure all four tanks received the correct delta changes
- Verify no tank level is negative after clamping

## Constraints / Guardrails
- Only one valve can be opened at a time
- Changes must be applied to all four tanks simultaneously
- Negative tank levels are clamped to 0

## Output
Updated water levels [A, B, C, D] after applying the valve's effect based on tank comparisons
