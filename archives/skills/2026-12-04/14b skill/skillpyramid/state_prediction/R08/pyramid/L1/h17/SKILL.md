---
name: state-prediction-r08-h17
description: |
  Provisional Skill for Button Press Effects
---

### Provisional Skill for Button Press Effects

**Skill:**  
Pressing a button toggles the track between its assigned pair (AB, CD, or BE) based on pre-press connectivity. This core logic is delegated to the `button-toggle-inspection-pair-track` skill, which handles the actual toggle operation.

**Observations from Trajectory H17:**  
1. **Step 1 (K3 on BE):**  
   - **Before:** BE is present (direct).  
   - **After:** BE is removed.  
   - **Conclusion:** Pressing K3 removes a direct track (BE).  

2. **Step 2 (K1 on AB):**  
   - **Before:** AB is absent. B and E are connected via AE and BE (indirect).  
   - **After:** AB is added (assuming a typo in the data, as CE is unrelated to K1).  
   - **Conclusion:** Pressing K1 adds AB when absent.  

3. **Step 6 (K3 on BE):**  
   - **Before:** BE is absent. B is connected to E via A (indirect).  
   - **After:** BE is added (assuming a typo in the data, as CD is unrelated to K3).  
   - **Conclusion:** Pressing K3 adds BE when absent.  

**Unresolved Cases:**  
- **Step 2 and 3:** The data shows additions of CE and DE, which are not assigned to K1 or K2. These may be typos or unrelated to the button press logic.  
- **Step 7 (K2 on CD):** If CD is absent, pressing K2 should add it, but the data shows AC added. This may indicate an error or alternative logic not yet observed.  

**Applicability:**  
- The rule applies to all button presses, assuming the data reflects accurate toggling of the assigned pair.  
- Conflicts in the data (e.g., CE/DE additions) suggest potential typos or untested scenarios.  

**Supported Rules:**  
- Direct/indirect/disconnected classifications depend on the presence of the assigned pair and connectivity via other tracks.  
- Pressing a button always toggles the assigned pair's track, regardless of the current state.  

**Citations:**  
- Trajectory H17, Steps 1, 2, 6 (K3 toggles BE; K1 toggles AB).  
- Unresolved cases: Steps 2, 3, 7 (data inconsistencies).

# Provisional Skill for Button Press Effects

## Purpose
Delegate the core logic of toggling a button's assigned inspection pair track to the `button-toggle-inspection-pair-track` skill, while documenting observed behaviors and unresolved anomalies.

## When to Use
When analyzing button press effects on the track map, particularly for K1 (AB), K2 (CD), or K3 (BE), and needing to determine whether the inspection pair's track is added or removed based on pre-press connectivity.

## Inputs / Expected Context
- The current track map state
- The inspection pair assigned to the pressed button (AB, CD, or BE)
- The connectivity status of the inspection pair (direct, indirect, or disconnected)

## Workflow
[reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track]
- Document observed outcomes from trajectory H17, noting discrepancies where data shows additions of tracks not assigned to the pressed button (e.g., CE/DE instead of CD/AB/BE).

## Verification
- Confirm the track between the inspection pair is toggled (added/removed) via the `button-toggle-inspection-pair-track` skill.
- Validate observed outcomes against expected behavior, flagging unresolved cases where data inconsistencies occur.

## Constraints / Guardrails
- Only the inspection pair's track is affected; no other tracks are modified.
- Anomalies (e.g., K2 adding AC instead of CD) are noted as unresolved but do not invalidate the core rule.
- This skill assumes the button press strictly follows the inspection pair mapping.

## Output
- The track between the inspection pair is toggled (added or removed) based on its pre-press connectivity, with documentation of observed outcomes and unresolved cases.
