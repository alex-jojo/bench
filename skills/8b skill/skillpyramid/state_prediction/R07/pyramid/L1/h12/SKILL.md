---
name: state-prediction-r07-h12
description: |
  Skill: Button K3 (BE) Edit Behavior with Reuse
---

```markdown
## Skill: Button K3 (BE) Edit Behavior

**Supported Rules:**
- **When stations BE are disconnected:** Pressing K3 toggles the track between BE, which may involve indirect connections.  
- **When stations BE are indirectly connected:** Pressing K3 toggles the track between BE, establishing or removing a direct link.  
- **When stations BE are directly connected:** Pressing K3 toggles the track between BE, disconnecting them.  

**Applicability:**
- The rule applies to the inspection pair BE (K3) in the context of the provided trajectory.  
- Observations from the trajectory (e.g., step 1: adding DE to connect E to D, step 3: adding BE) confirm indirect-to-direct transitions.  

**Unresolved Cases:**
- If stations BE are connected via multiple routes, the effect of K3 is ambiguous (e.g., whether it removes BE or adds another track).  
- The rule assumes the edit targets a track connected to E; deviations (e.g., adding BC) would require further evidence.  

**Evidence:**
- Trajectory ID H12:  
  - Step 1: BE disconnected → toggled BE (indirect).  
  - Step 3: BE indirectly connected → toggled BE (direct).  
  - Step 6: BE directly connected → toggled BE (disconnected).  

[reuse skill: toggle-inspection-pair-track | when: K3 is pressed | provides: toggles BE track]
