---
name: state-prediction-r02-h15
description: |
  Manages track toggling via inspection pairs using shared classification logic, with context-specific post-toggle analysis.
---

### Skill: Track Toggle via Inspection Pairs  
**Applicability**:  
- **K1 (AB)**: Toggles the direct track between A and B. Initially disconnected (no AB track).  
- **K2 (CD)**: Toggles the direct track between C and D. Initially direct (CD present).  
- **K3 (BE)**: Toggles the direct track between B and E. Initially disconnected (no BE track).  

**Rules**:  
1. **Button Press Effect**: Each button press toggles the track between the two stations in `inspection_pairs`.  
   - If the track exists, it is removed; if absent, it is added.  
2. **Classification Before Press**:  
   - **Direct**: Track exists between the pair.  
   - **Disconnected**: Track does not exist.  
   - **Indirect/Disconnected**: No direct track, but paths via other stations may exist (e.g., AB via CE if CD is present).  

**Unresolved Cases**:  
- **Step 6 in Trajectory H15**: Pressing K2 (CD) removes CD, but the after-state adds BC. This contradicts the expected behavior, suggesting possible data inconsistency or untested edge cases (e.g., indirect connections via other tracks).  

**Evidence**:  
- **Trajectory H15**: Steps 1–6 demonstrate consistent toggle behavior for K1 (AB) and K2 (CD), but step 6’s outcome for K2 (CD) deviates, indicating potential errors or unexplored interactions.  

**Conclusion**:  
The skill holds for K1 and K2, but K3’s behavior in step 3 (adding BE) aligns with the toggle rule. Step 6’s anomaly requires further validation.

### Workflow  
1. [reuse skill: track-toggle-and-connectivity-classification | when: button press on inspection pair | provides: track toggle + connectivity classification]  
   - This skill handles the core toggle operation and pre-press classification logic.  
2. **Post-Toggle Analysis**:  
   - If the classification result is "indirect" or "disconnected", verify connectivity via BFS/DFS for indirect paths.  
   - Log discrepancies like the K2 anomaly for further investigation.
