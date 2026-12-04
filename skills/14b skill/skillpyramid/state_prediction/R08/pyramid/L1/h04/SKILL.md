---
name: state-prediction-r08-h04
description: |
  Provisional Skill for Instance H04 with reused toggle logic
---

### Provisional Skill for Instance H04

**Observed Rule:**  
Pressing a button toggles the track between its assigned pair (AB, CD, or BE) based on pre-press connectivity. This operation is delegated to the shared atomic skill for track toggling.

**Evidence from Trajectory H04:**  
- **Step 1 (K3, BE):**  
  - Before: BE is directly connected.  
  - Action: K3 removes BE.  
  - After: BE is absent.  
  - Confirmed: Direct → Remove.  

- **Step 3 (K1, AB):**  
  - Before: A and B are disconnected (no track or path).  
  - Action: K1 adds AB.  
  - After: AB is present.  
  - Confirmed: Disconnected → Add.  

- **Step 4 (K2, CD):**  
  - Before: CD is directly connected.  
  - Action: K2 removes CD.  
  - After: CD is absent.  
  - Confirmed: Direct → Remove.  

**Unresolved Cases:**  
- **Step 2 (K3, BE):**  
  - Before: B and E are disconnected (no track or path).  
  - Action: K3 is expected to add BE, but AD is removed instead.  
  - **Contradiction:** AD is not part of the K3 pair (BE). This suggests an inconsistency in the trajectory or an untested interaction.  

- **Step 5 (K1, AB):**  
  - Before: AB is directly connected.  
  - Action: K1 is expected to remove AB, but AB remains in the final state.  
  - **Contradiction:** The final state includes AB, implying the press did not remove it.  

**Skill Summary:**  
- **Rule:** Press a button to add/remove its assigned track: *remove if direct*, *add if indirect/disconnected*.  
- **Applicability:** Confirmed for H04-1, H04-3, H04-4.  
- **Unresolved:** H04-2 and H04-5 show inconsistent outcomes; need more data.

## Purpose
Delegate track toggling for inspection pairs (AB, CD, BE) based on pre-press connectivity using a shared atomic skill.

## When to Use
When a button (K1, K2, or K3) is pressed, and the goal is to determine whether the inspection pair's track is added or removed based on its current connectivity state.

## Inputs / Expected Context
- The current track map state
- The inspection pair assigned to the pressed button (AB, CD, or BE)
- The connectivity status of the inspection pair (direct, indirect, or disconnected)

## Workflow
[reuse skill: button-toggle-inspection-pair-track | when: button press | provides: track toggle based on connectivity]

## Verification
- Confirm the track between the inspection pair is toggled (added or removed) based on its pre-press connectivity.
- Note any anomalies where the button affects tracks outside its assigned pair (e.g., K2 adding AC instead of CD).

## Constraints / Guardrails
- Only the inspection pair's track is affected; no other tracks are modified.
- Anomalies (e.g., K2 adding AC instead of CD) are noted as unresolved but do not invalidate this core rule.
- This skill assumes the button press strictly follows the inspection pair mapping.

## Output
- The track between the inspection pair is toggled (added or removed) based on its pre-press connectivity.
