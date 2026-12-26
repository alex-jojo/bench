---
name: state-prediction-r02-h13
description: |
  Skill: Track Toggle via Inspection Pairs with Reuse
---

### Skill: Track Toggle via Inspection Pairs with Reuse

**Supported Rules:**  
- **Button Action:** Pressing a button toggles the presence of the track between the two stations specified in the `inspection_pairs`.  
- **State Preservation:** All tracks not specified in the inspection pair remain unchanged.  
- **Effect Determination:** The button’s effect depends on the current state of the target track (add if absent, remove if present).  

**Applicability:**  
- This rule applies to all button presses in the instance, as evidenced by the trajectory.  

**Unresolved Cases:**  
- **Ambiguity in Example:** The trajectory includes steps where tracks not directly tied to the inspection pairs (e.g., BC, DE) appear. This could indicate:  
  - A **typo** in the example (e.g., K2 should toggle BC instead of CD).  
  - An **untested possibility** where button presses indirectly influence other tracks (e.g., via route connectivity).  
- **Indirect Connections:** The skill does not explicitly account for indirect routes (e.g., BC connected via A-D-E). However, the terminal reward (goal achieved) in the example suggests that indirect paths are valid, though not directly tied to button actions.  

**Evidence:**  
- The trajectory confirms that **K2 toggles CD** (step 1: CD added, step 3: CD removed).  
- **K3 toggles BE** (step 2: BE added, step 5: BE added again, implying removal in step 4).  
- **K1 toggles AB** (step 4: AB removed).  

**Workflow**  
1. [reuse skill: track-toggle-and-connectivity-classification | when: button press | provides: toggle and classification]  
2. Confirm the track's presence/absence after toggling.  
3. Validate connectivity via BFS/DFS for indirect paths (handled by the classification skill).  

**Verification**  
- Confirm the track's presence/absence after toggling.  
- Validate connectivity via BFS/DFS for indirect paths.  

**Constraints / Guardrails**  
- Only modifies the track specified in `inspection_pairs`.  
- Classification depends solely on the map state **before** the toggle.  
- Assumes undirected, unique tracks (no parallel connections).  

**Output**  
- Updated track state (added/removed).  
- Classification result: "direct", "indirect", or "disconnected".
