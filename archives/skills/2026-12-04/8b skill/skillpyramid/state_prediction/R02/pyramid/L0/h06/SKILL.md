---
name: state-prediction-r02-h06
description: |
  Skill: Button Press Effect and Connectivity Classification with Reused Track Toggle Logic
---

### Skill: Button Press Effect and Connectivity Classification

**Supported Rules:**  
- **Button Toggle Rule:** Pressing a button toggles the direct track between its assigned pair (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE).  
- **Connectivity Classification Rule:** Before a button press, the relationship between the inspection pair is determined by:  
  - **Direct** if the track exists.  
  - **Indirect** if the stations are connected via other tracks (e.g., A-B via C).  
  - **Disconnected** if no path exists between the stations.  

**Applicability:**  
- This rule applies to all button presses in the instance. The toggle effect is consistent across states.  
- Connectivity classification depends on the current map state, including existing tracks and indirect paths.  

**Unresolved Cases:**  
- **Ambiguity in Indirect Paths:** If multiple indirect paths exist (e.g., A-B via C or D), the classification remains "indirect" regardless of the specific route.  
- **Unobserved States:** The skill does not account for scenarios where the button's effect interacts with non-adjacent tracks (e.g., K3 toggling BE could indirectly affect other connections).  

**Evidence from Trajectory H06:**  
- **Step 1 (K1: AB):** Before the press, AB was absent, but A-B was connected via AC-BC (indirect). Pressing K1 added AB (direct).  
- **Step 2 (K2: CD):** Before the press, CD was present (direct). Pressing K2 removed CD (indirect via AC-AD).  
- **Step 3 (K2: CD):** Before the press, CD was absent, but C-D was connected via AC-AD (indirect). Pressing K2 added CD (direct).  
- **Step 4 (K1: AB):** Before the press, AB was present (direct). Pressing K1 removed AB (indirect via AC-BC).  
- **Step 5 (K3: BE):** Before the press, BE was absent, but B-E was connected via BC-CE (indirect). Pressing K3 added BE (direct).  

**Workflow**  
1. [reuse skill: state-prediction-r02-h02 | when: button press | provides: track toggle + connectivity classification]  
   - Trigger the narrower skill to handle track toggling and pre-press classification.  
2. **Record Outcome:** Log the track's presence/absence and classification result.  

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
