---
name: state-prediction-tk09-h20
description: |
  Provisional Skill: Valve Behavior from Trajectory H20 with Reused Comparison Logic
---

### Provisional Skill: Valve Behavior from Trajectory H20

**Supported Rules:**
- **V3 (C-D):**  
  - **EQUAL (C = D):** Applies `[-1, -1, +1, 0]` (observed in steps 1 and 6).  
  - **HIGH (C > D):** Applies `[0, 0, +1, 0]` (observed in steps 2 and 7).  
- **V2 (B-C):**  
  - **LOW (B < C):** Applies `[0, 0, 0, +1]` (observed in steps 3 and 5).  
- **V1 (A-B):**  
  - **HIGH (A > B):** Applies `[0, 0, +1, +1]` (observed in step 8).  

**Unresolved Cases:**  
- **V1 (A-B):** No evidence for EQUAL (A = B) or LOW (A < B).  
- **V2 (B-C):** No evidence for EQUAL (B = C) or HIGH (B > C).  
- **V3 (C-D):** No evidence for LOW (C < D).  

**Observations:**  
- The trajectory confirms specific four-tank changes for the tested comparison cases (EQUAL, HIGH, LOW).  
- Untested cases (e.g., V1 in EQUAL, V2 in HIGH) remain possible and cannot be ruled out.  

**Trajectory ID:** H20  
**Evidence:** Confirms fixed changes for observed comparison cases. No contradictions detected.

## Purpose
Provide valve-specific behavior rules for trajectory H20, delegating comparison logic to a shared skill.

## When to Use
When executing trajectory H20 and opening a valve (V1, V2, or V3) with known comparison rules.

## Inputs / Expected Context
- Current water levels [A, B, C, D]
- Specific valve to open (V1, V2, or V3)
- Predefined effect rules from **Supported Rules** section (see above)

## Workflow
1. Identify the valve to open (V1, V2, or V3).
2. Retrieve the predefined effect rules for the valve from the **Supported Rules** section.
3. [reuse skill: valve-comparison-effect-determination | when: valve opened | provides: updated water levels]
4. Return the updated water levels [A, B, C, D] from the reused skill.

## Verification
- Confirm the correct valve and its associated rules were used.
- Validate the output levels match the expected changes from **Supported Rules** for tested cases.
- Ensure no tank level is negative after clamping (handled by reused skill).

## Constraints / Guardrails
- Only one valve can be opened at a time (handled by reused skill).
- Effect rules are limited to those defined in **Supported Rules**.
- Untested cases may produce undefined behavior (per original observations).

## Output
Updated water levels [A, B, C, D] after applying valve-specific rules via reused comparison logic.
