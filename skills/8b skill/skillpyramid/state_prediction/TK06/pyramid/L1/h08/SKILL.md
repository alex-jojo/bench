---
name: state-prediction-tk06-h08
description: |
  Skill: Valve Delta Rules from Trajectory H08 with shared delta application
---

### Skill: Valve Delta Rules from Trajectory H08

**Supported Rules:**
- **V2 (B-C connection):**
  - **LOW (B < C):** Trigger delta application with `[+1, 0, -1, -1]`  
  - **EQUAL (B = C):** Trigger delta application with `[+1, 0, 0, 0]`  
  - **HIGH (B > C):** Trigger delta application with `[0, 0, +1, -1]`  
- **V3 (C-D connection):**
  - **LOW (C < D):** Trigger delta application with `[0, +1, 0, -1]`  
- **V1 (A-B connection):**
  - **HIGH (A > B):** Trigger delta application with `[+1, 0, -1, +1]`  

**Unresolved Cases:**
- **V1 (EQUAL or LOW):** No data to determine deltas.
- **V3 (EQUAL or HIGH):** No data to determine deltas.
- **V2 (EQUAL or HIGH):** Only LOW and EQUAL are confirmed.

**Observations:**
- The trajectory successfully reaches the goal within the budget using the above rules.
- Rules are consistent across steps, but untested cases remain possible alternatives.  
- **Cited Trajectory:** H08 (steps 1–7).

## Purpose
Apply valve-specific delta rules using a shared atomic operation for tank level updates.

## When to Use
- When applying delta rules for V1, V2, or V3 based on tank comparisons.
- After determining the comparison case (HIGH/EQUAL/LOW) for the valve's connected tanks.

## Inputs / Expected Context
- `valve`: V1, V2, or V3.
- `before`: [A, B, C, D] tank levels before valve action.
- `comparison_case`: Determined from tank levels (HIGH/EQUAL/LOW).

## Workflow
1. **Determine Valve and Comparison Case**: Identify the valve and its connected tanks.
2. **Determine Delta Vector**:
   - For **V1 (A-B)**: 
     - If **HIGH (A > B)**: Use `[+1, 0, -1, +1]`
     - Else: No defined delta (unresolved)
   - For **V2 (B-C)**:
     - If **LOW (B < C)**: Use `[+1, 0, -1, -1]`
     - If **EQUAL (B = C)**: Use `[+1, 0, 0, 0]`
     - Else: No defined delta (unresolved)
   - For **V3 (C-D)**:
     - If **LOW (C < D)**: Use `[0, +1, 0, -1]`
     - Else: No defined delta (unresolved)
3. **Trigger Delta Application**:
   ```text
   [reuse skill: apply-delta-vector-based-on-comparison | when: valve action | provides: delta application]
   ```
   Pass `valve`, `before`, and the determined `delta_vector` to the shared skill.
4. **Use Returned Levels**: Use the updated [A, B, C, D] from the shared skill.

## Verification
- Confirm the shared skill returns updated levels with deltas applied.
- Ensure no tank levels drop below zero.
- Validate delta matches expected rules for the valve and comparison case.

## Constraints / Guardrails
- Requires correct comparison_case determination.
- Unresolved cases (e.g., V1 EQUAL) may require additional rules.
- Depends on the shared skill's delta definitions for proper operation.

## Output
- Updated [A, B, C, D] tank levels after applying valve-specific deltas.
