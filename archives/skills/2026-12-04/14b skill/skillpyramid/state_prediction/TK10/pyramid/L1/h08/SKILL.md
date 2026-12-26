---
name: state-prediction-tk10-h08
description: |
  Valve Action Rules for Trajectory H08 with Reused Comparison Logic
---

### Provisional Skill for Valve Actions

**Supported Rules from Observations (Trajectory H08):**

1. **V1 (A-B):**  
   - **When A > B (HIGH):**  
     - A increases by **+1**, C decreases by **-1**, D increases by **+1**.  
     - *Observed in steps 2 and 5.*  

2. **V2 (B-C):**  
   - **When B = C (EQUAL):**  
     - B decreases by **-1**, D increases by **+1**.  
     - *Observed in steps 1 and 3.*  
   - **When B < C (LOW):**  
     - D increases by **+1** (B and C remain unchanged).  
     - *Observed in step 6.*  

3. **V3 (C-D):**  
   - **When C < D (LOW):**  
     - No changes occur.  
     - *Observed in step 4.*  

---

**Unresolved Cases (Untested Possibilities):**  
- **V2 (B-C) when B > C (HIGH):** No evidence exists for this scenario.  
- **V3 (C-D) when C > D (HIGH):** No evidence exists for this scenario.  

---

**Applicability:**  
- The rules above apply to the observed conditions in H08.  
- Untested cases (e.g., V2-HIGH or V3-HIGH) remain unconfirmed and require further evidence.  

**Cited Trajectory:**  
- **H08:** Steps 1–7 establish the above patterns.

## Inputs / Expected Context
- Current water levels of all four tanks [A, B, C, D]
- The specific valve being opened (V1, V2, or V3)

## Workflow
1. [reuse skill: tank-comparison-level-adjustment | when: valve action triggered | provides: updated tank levels based on comparison state]
2. Verify that the returned levels align with the observed rules for the specific valve and comparison state (e.g., V1-HIGH → A+1, C-1, D+1)
3. If discrepancies occur, log as untested case and apply only confirmed rules

## Verification
- Confirm that the reuse reference correctly delegates comparison evaluation and level adjustment
- Ensure output levels match predefined rules for tested scenarios
- Flag untested cases for further validation

## Constraints / Guardrails
- Only one valve is active at a time (as specified in the action)
- Changes are applied to all tanks simultaneously
- Negative tank levels are clamped to 0
- Untested scenarios (V2-HIGH, V3-HIGH) require explicit validation before use

## Output
The updated water levels of all four tanks [A, B, C, D] after applying H08-specific adjustments based on the shared comparison logic
