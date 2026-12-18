---
name: state-prediction-r07-h06
description: |
  Skill: Button Action Rules Based on Inspection Pairs with Reused Toggle Logic
---

### Skill: Button Action Rules Based on Inspection Pairs  
**Applicability:**  
- **K1 (AB):** Toggles the track between A and B.  
- **K2 (CD):** Toggles the track between C and D.  
- **K3 (BE):** Toggles the track between B and E.  

**Observations from Trajectory H06:**  
1. **K1 (AB):**  
   - **Before press:** Track AB exists (direct connection).  
   - **After press:** Track AB remains (conflict with expected toggle; likely a trajectory error or untested edge case).  
2. **K3 (BE):**  
   - **Before press:** Track BE absent (disconnected).  
   - **After press:** Track BE added (direct).  
   - **Before press (step 3):** Track BE exists (direct).  
   - **After press:** Track BE removed (disconnected).  
3. **K2 (CD):**  
   - **Before press (step 4):** Track CD exists (direct).  
   - **After press:** Track CD removed (disconnected).  
4. **K1 (AB):**  
   - **Before press (step 5):** Track AB absent (disconnected).  
   - **After press:** Track AB removed (conflict; likely trajectory error).  

**Unresolved Cases:**  
- **K1's first press (step 1):** The track AB remains after toggling, contradicting expected behavior. This could indicate a trajectory error, a misinterpretation of the action, or an untested rule (e.g., K1 affects a different track).  
- **CE Addition:** In step 1, the track CE appears without direct association to any button, suggesting unaccounted edits or a rule not yet observed.  

**Conclusion:**  
The skill assumes buttons toggle their inspection pair tracks. While most steps align with this rule, discrepancies in step 1 and the unexplained addition of CE indicate unresolved cases. Future tasks should validate these edge cases.

## Workflow
[reuse skill: toggle-inspection-pair-track | when: button press and inspection pair is known | provides: deterministic track toggle between inspection pair stations]

## Verification
- Confirm that the track between the inspection pair stations is present or absent based on the toggle action.
- Ensure no other tracks are modified outside the inspection pair.

## Constraints / Guardrails
- Only affects the track directly specified by the inspection pair.
- Does not handle indirect connections or other track modifications beyond the inspection pair.

## Output
The updated map state with the toggled track between the inspection pair stations.
