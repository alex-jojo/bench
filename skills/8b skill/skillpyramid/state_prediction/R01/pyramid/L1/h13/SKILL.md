---
name: state-prediction-r01-h13
description: |
  Skill: Track Toggle Rules via Inspection Pairs with Relationship Classification
---

### Skill: Track Toggle Rules via Inspection Pairs with Relationship Classification

**Supported Rules:**  
- **K1 (AB)** toggles the presence of the AB track.  
- **K2 (CD)** toggles the presence of the CD track.  
- **K3 (BE)** toggles the presence of the BE track.  

**Applicability:**  
- These rules are confirmed by the trajectory (e.g., pressing K1 removes AB, then re-adds it later).  
- The sequence of button presses in the trajectory (K1, K3, K3, K1, K2, K2) directly manipulates the specified tracks, aligning with the observed changes in the track map.  

**Unresolved Cases:**  
- **AD, AE, BC tracks:** These are not part of any inspection pair. Their presence in the goal state (e.g., AD, AE, BC) suggests they were added through other means (e.g., implicit track additions or errors in the recorded data). The evidence does not clarify how these tracks were introduced.  
- **DE track:** Initially present, but missing in later steps (e.g., step 3). Since DE is not tied to any inspection pair, its removal contradicts the expectation that it should remain unchanged. This may indicate an unrecorded track modification or data inconsistency.  

**Observations:**  
- The trajectory’s success (reward=1) confirms that toggling AB, CD, and BE via K1, K2, K3 can achieve the goal.  
- The evidence rules out the possibility that the inspection pairs affect tracks outside their specified pairs (e.g., K3 affecting DE).  
- The untested possibility remains that AD, AE, BC, and DE were modified by external factors not captured in the inspection pairs.  

**Example:**  
In step 4, pressing K1 (AB) re-adds AB to the map, confirming K1’s toggle effect. However, the presence of AE and BC in the final goal state (without direct inspection pair ties) highlights unresolved cases.  

**Conclusion:**  
The skill relies on the verified toggle behavior of K1, K2, and K3. However, the presence of tracks not tied to these pairs in the goal state introduces ambiguity, requiring further investigation.

## Workflow
1. [reuse skill: track-toggle-classification | when: assessing track state | provides: relationship classification]  
   Classify the inspection pair's relationship (direct, indirect, disconnected) before toggling.  
2. Toggle the track specified by the inspection pair:  
   - Add the track if absent.  
   - Remove the track if present.  
3. Validate the toggle aligns with the observed trajectory changes.  

## Verification
- Confirm the track's presence/absence matches the toggle action.  
- Validate the classification aligns with the map state before the press.  

## Constraints / Guardrails
- Only affects the track specified in the inspection pair.  
- Assumes the same button and relationship always select the same edit.  
- Does not account for indirect paths unless explicitly tracked.  
- Unresolved cases involving tracks outside inspection pairs remain unaddressed.

## Output
- Classification of the inspection pair (direct, indirect, disconnected) before the toggle.  
- Updated track state after the toggle.
