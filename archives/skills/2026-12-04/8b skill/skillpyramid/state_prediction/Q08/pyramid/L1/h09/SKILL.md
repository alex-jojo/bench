---
name: state-prediction-q08-h09
description: |
  Skill: Color-Specific Rearrangement Rules for Key Presses with Reuse
---

### Skill: Color-Specific Rearrangement Rules for Key Presses with Reuse

**Supported Rules:**
1. **K1 (G) - BOTH_LEFT (cards in positions 1–3):**  
   [reuse skill: detect-position-case-and-move | when: K1 pressed with BOTH_LEFT | provides: position-case-specific movement]  
   *Example:* In trajectory `H09`, pressing K1 on initial queue `["R41","G72","G75","B27","B23","R85"]` (G cards at positions 2 and 3) resulted in `["R41","G72","B27","B23","R85","G75"]` (G75 moved to position 6).

2. **K3 (B) - SPLIT (cards in both halves):**  
   [reuse skill: detect-position-case-and-move | when: K3 pressed with SPLIT | provides: position-case-specific movement]  
   *Example:* Pressing K3 on `["R41","G72","B27","B23","R85","G75"]` (B cards at positions 3 and 4) resulted in `["G75","R41","G72","B27","B23","R85"]` (B cards shifted to positions 4 and 5).

3. **K2 (R) - SPLIT (cards in both halves):**  
   [reuse skill: detect-position-case-and-move | when: K2 pressed with SPLIT | provides: position-case-specific movement]  
   *Example:* Pressing K2 on `["G75","R41","G72","B27","B23","R85"]` (R cards at positions 2 and 6) resulted in `["G75","G72","B27","B23","R85","R41"]` (R cards shifted to positions 5 and 6).

4. **K2 (R) - BOTH_RIGHT (cards in positions 4–6):**  
   [reuse skill: detect-position-case-and-move | when: K2 pressed with BOTH_RIGHT | provides: position-case-specific movement]  
   *Example:* Pressing K2 on `["G75","G72","B27","B23","R85","R41"]` (R cards at positions 5 and 6) resulted in `["G75","G72","R85","B23","B27","R41"]` (R85 moved to position 3).

**Unresolved Cases:**
- **K3 (B) - BOTH_LEFT or BOTH_RIGHT:** No evidence provided.  
- **K2 (R) - BOTH_LEFT:** No evidence provided.  
- **K1 (G) - SPLIT:** No evidence provided.  

**Applicability:**  
These rules apply to the observed cases in trajectory `H09`. Other scenarios may behave differently, as the evidence does not generalize beyond the given steps. Always verify effects in new contexts.
