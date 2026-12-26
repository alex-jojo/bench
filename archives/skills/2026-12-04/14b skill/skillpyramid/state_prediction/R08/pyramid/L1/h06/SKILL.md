---
name: state-prediction-r08-h06
description: |
  Skill: Button Press Effects on Track Map with Reuse
---

### Skill: Button Press Effects on Track Map with Reuse

**Observed Rules:**
- **K1 (AB):** Toggles the presence of the AB track. If AB is present, it is removed; if absent, it is added. In one observed case (step 3), pressing K1 added **CE** instead of AB, suggesting an untested possibility.
- **K2 (CD):** Removes the **BC** track (observed in step 1 of trajectory H06). This does not align with the inspection pair CD, indicating a possible rule not tied to the inspection pair directly.
- **K3 (BE):** Removes the **BE** track (observed in step 2 of trajectory H06), consistent with the inspection pair BE.

**Applicability:**
- K1 and K3 show consistent effects in their respective steps (toggling AB and removing BE). K2’s effect (removing BC) is unexplained by the inspection pair CD and may be a special case or error.
- The addition of **CE** via K1 in step 3 remains untested and could be an anomaly or a secondary rule not yet confirmed.

**Unresolved Cases:**
- Why K2 removes **BC** instead of toggling **CD** (its inspection pair)? This contradicts the stated relationship between buttons and inspection pairs.
- The addition of **CE** via K1 in step 3 is untested and may not be reproducible in other states.

**Trajectory Cite:**  
- Trajectory H06, steps 1–5:  
  - Step 1: K2 removes BC.  
  - Step 2: K3 removes BE.  
  - Step 3: K1 adds CE (untested).  
  - Steps 4–5: K1 toggles AB (consistent).  

**Conclusion:**  
The core rule for K1 and K3 is now handled by the [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track]. Anomalies like K2's BC removal and K1's CE addition remain unresolved but do not invalidate the core rule. Further data is needed to confirm rules.

## Workflow
1. Use [reuse skill: button-toggle-inspection-pair-track | when: button press | provides: toggle inspection pair track] to determine the effect of the button press on the inspection pair's track.
2. Apply the result of the reuse skill to the track map.
3. Note any observed anomalies (e.g., K2 removing BC, K1 adding CE) as unresolved cases.

## Verification
- Confirm the track between the inspection pair is toggled (added or removed) based on its pre-press connectivity via the reuse skill.
- Document any deviations from expected behavior as unresolved cases.

## Constraints / Guardrails
- Only the inspection pair's track is affected; no other tracks are modified.
- Anomalies (e.g., K2 adding AC instead of CD) are noted as unresolved but do not invalidate this core rule.
- This skill assumes the button press strictly follows the inspection pair mapping, with exceptions documented.
