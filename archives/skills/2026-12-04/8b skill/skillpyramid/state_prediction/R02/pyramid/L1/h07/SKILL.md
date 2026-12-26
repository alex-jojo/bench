---
name: state-prediction-r02-h07
description: |
  Skill: Button Press Toggle and Connection Classification with shared track operations
---

### Skill: Button Press Toggle and Connection Classification with shared track operations

**Rules:**  
- **Button Press Effect:** Pressing a button corresponding to a pair (X,Y) toggles the track between X and Y using [reuse skill: track-toggle-and-connectivity-classification | when: button press | provides: track toggle and classification].  
- **Connection Classification:** The classification result is determined by the shared skill's analysis of pre-press connectivity.  

**Applicability:**  
- This rule applies universally for all button presses in this instance.  

**Evidence from Trajectory (H07):**  
- **Step 1 (K3: BE):** Before pressing, B and E were disconnected (initial tracks: AE, DE). The shared skill would classify this as disconnected.  
- **Step 2 (K1: AB):** Before pressing, A and B were indirectly connected via E (tracks: AE, BE, DE). The shared skill would classify this as indirect.  
- **Step 3 (K3: BE):** Before pressing, B and E were directly connected (track: BE). The shared skill would classify this as direct.  
- **Step 4 (K1: AB):** Before pressing, A and B were directly connected (track: AB). The shared skill would classify this as direct.  

**Unresolved Cases:**  
- **Ambiguity in Step 4:** The after-state includes CD, which is not explained by pressing K1 (AB). This suggests a potential typo (e.g., K2: CD) or an unaccounted track addition. However, the skill remains valid for the documented steps.  

**Conclusion:**  
The button press delegates track toggling and classification to the shared skill, ensuring consistent behavior across all inspection pairs. The evidence supports this rule, but the presence of other tracks may alter indirect connections.
