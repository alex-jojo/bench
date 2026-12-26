---
name: state-prediction-tk10-h16
description: |
  Skill: Valve Action Effects Based on Tank Comparisons (Delegates to Shared Logic)
---

### Skill: Valve Action Effects Based on Tank Comparisons (Delegates to Shared Logic)

**Observed Rules:**
1. **V2 (B vs C) - HIGH (B > C):**  
   - **A** increases by 1.  
   - **B** decreases by 1.  
   - **C** remains unchanged.  
   - **D** decreases by 1.  
   *Evidence:* Steps 1–3 of trajectory H16 (before: [7,11,8,5] → [8,10,8,4], etc.).

2. **V3 (C vs D) - HIGH (C > D):**  
   - **B** increases by 1.  
   - **C** decreases by 1.  
   - **A** and **D** remain unchanged.  
   *Evidence:* Step 4 of trajectory H16 (before: [10,8,8,2] → [10,9,7,2]).

**Applicability:**  
- These rules apply when the specified valve is opened **only** for the observed comparison states (HIGH for V2 and V3 in the given trajectory).  
- **Untested Possibilities:**  
  - V2 behavior for EQUAL (B = C) or LOW (B < C).  
  - V3 behavior for EQUAL (C = D) or LOW (C < D).  
  - V1 behavior for any comparison state.  

**Unresolved Cases:**  
- No evidence exists for other comparison states or valves (V1) in this trajectory.  
- Cannot confirm if changes are consistent across all instances of the same comparison state.  

**Caveats:**  
- A single trajectory does not establish universal rules (e.g., "always" or "never").  
- Trajectory H16 shows V2’s HIGH case is reliable here but does not rule out exceptions.  
- The core comparison logic and level adjustments are now delegated to [reuse skill: tank-comparison-level-adjustment | when: valve opened | provides: evaluate tank comparison and apply level changes].

**Workflow (Updated):**
1. Identify the valve being opened (V1, V2, or V3).
2. [reuse skill: tank-comparison-level-adjustment | when: valve opened | provides: evaluate tank comparison and apply level changes]
3. Record the resulting tank levels after the adjustment.

**Verification (Updated):**
- Confirm that the comparison state (HIGH/EQUAL/LOW) matches the actual tank levels before adjustment.
- Ensure that the level changes are applied exactly as defined by the shared logic for the valve and comparison state.
- Verify that no tank level falls below 0 after adjustments.

**Constraints / Guardrails:**
- Only one valve is active at a time (as specified in the action).
- Changes are applied to all tanks simultaneously.
- Negative tank levels are clamped to 0.
- The shared skill now handles all comparison states and valve types, including untested cases.

**Output:**
The updated water levels of all four tanks [A, B, C, D] after applying the valve-specific adjustments based on the comparison state, with untested cases now governed by the shared logic.
