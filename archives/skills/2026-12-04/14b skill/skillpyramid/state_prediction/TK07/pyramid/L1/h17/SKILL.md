---
name: state-prediction-tk07-h17
description: |
  Provisional Skill for Valve Actions Using Shared Comparison Evaluation
---

### Provisional Skill for Valve Actions Using Shared Comparison Evaluation

**Observed Rules:**
1. **V3 (C-D comparison):**
   - **EQUAL (C = D):** Increases B and C by +1, others unchanged. *(Observed in step 1 of H17)*
   - **HIGH (C > D):** Increases A and C by +1, decreases B by -1, D unchanged. *(Observed in steps 2 and 4 of H17)*

2. **V2 (B-C comparison):**
   - **HIGH (B > C):** Decreases C by -1, others unchanged. *(Observed in step 3 of H17)*

3. **V1 (A-B comparison):**
   - **HIGH (A > B):** Decreases B by -1, increases C by +1, others unchanged. *(Observed in step 5 of H17)*

**Unresolved Cases:**
- **V1 (EQUAL/Low A-B):** No evidence; effects unknown.
- **V2 (EQUAL/Low B-C):** No evidence; effects unknown.
- **V3 (Low C-D):** No evidence; effects unknown.

**Applicability:**
- Apply observed rules only when the comparison matches the tested condition (e.g., V3's HIGH case requires C > D).
- Avoid assuming untested scenarios (e.g., V1's EQUAL case). 

**Workflow:**
1. [reuse skill: valve-comparison-state-evaluator | when: valve action is requested | provides: comparison state (HIGH/EQUAL/LOW)]
2. For the specified valve, use the evaluator to determine the comparison state between its assigned tanks:
   - V1: A vs B
   - V2: B vs C
   - V3: C vs D
3. Apply the corresponding level changes based on the observed rules:
   - If V3 returns EQUAL: B += 1, C += 1
   - If V3 returns HIGH: A += 1, C += 1, B -= 1
   - If V2 returns HIGH: C -= 1
   - If V1 returns HIGH: B -= 1, C += 1
4. Clamp all tank levels to ≥ 0 after applying changes.

**Trajectory Evidence:**
- **H17:** Confirms rules for V3 (EQUAL/HIGH), V2 (HIGH), and V1 (HIGH). No conflicting data.

**Constraints / Guardrails:**
- Only applies observed rules for tested comparison states
- Does not assume behavior for untested scenarios
- All tank level changes are applied simultaneously
- Negative levels are clamped to 0

**Output:**
- Updated water levels in tanks A, B, C, D after applying the valve action based on observed rules.
