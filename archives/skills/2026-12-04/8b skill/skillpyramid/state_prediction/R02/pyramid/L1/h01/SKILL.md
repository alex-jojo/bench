---
name: state-prediction-r02-h01
description: |
  Predicts track state and relationship classification by reusing track toggle and connectivity analysis capabilities.
---

### Skill Output

**Skill:**  
[reuse skill: track-toggle-and-connectivity-classification | when: button press on inspection pair | provides: track toggle + connectivity classification]

**Applicability:**  
- **Supported by Trajectory H01:**  
  - **K2 (CD):** Pressing K2 toggles the CD track, confirming the reuse of the toggle rule.  
  - **K3 (BE):** Pressing K3 modifies the BE track, aligning with the shared toggle behavior.  
  - **K1 (AB):** Pressing K1 adds AB, demonstrating the reuse of track modification logic.  

**Unresolved Cases:**  
- **Indirect Effects:** While the core toggle rule is validated, steps like adding BC after pressing K2 (CD) suggest potential indirect influences. However, these remain unverified and outside the scope of the shared capability.  

**Observations:**  
- The **direct connection** between stations in `inspection_pairs` is toggled by the button press.  
- **Indirect or disconnected** relationships between other stations (e.g., AB in step 5) are not explicitly tied to the button’s action, leaving room for alternative explanations.  

**Citations:**  
- Trajectory H01 steps 1–6 demonstrate consistent toggle behavior for K2 (CD) and K3 (BE).  
- Step 2’s addition of BC after pressing K2 (CD) introduces ambiguity but does not invalidate the core rule.  

**Workflow**  
1. **Identify Inspection Pair:** Extract the station pair from `inspection_pairs` using the pressed button.  
2. **Invoke Shared Capability:** Call `track-toggle-and-connectivity-classification` with the inspection pair, `current_tracks`, and button identifier.  
3. **Classify Relationship:** Use the shared skill’s output to determine if the stations are directly connected, indirectly connected, or disconnected.  

**Verification**  
- Confirm the classification result matches expected connectivity states (direct/indirect/disconnected).  
- Validate that track modifications align with the shared skill’s toggle logic.  

**Constraints / Guardrails**  
- Only applies to inspection pairs defined in `inspection_pairs`.  
- Relies on the shared skill’s pre-press state analysis for classification.  
- Assumes undirected, unique tracks (no parallel connections).  

**Output**  
- Classification result: "direct", "indirect", or "disconnected".  
- Updated track state (added/removed) from the shared skill’s operation.
