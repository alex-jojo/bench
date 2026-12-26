---
name: state-prediction-r02-h14
description: |
  Skill: Track Toggle Effects on Connectivity
---

### Skill: Track Toggle Effects on Connectivity

**Supported Rules:**  
1. **Button Press Toggles Track:** Pressing a button (K1, K2, or K3) toggles the presence of the track associated with the button. If the track exists, it is removed; if absent, it is added.  
2. **Initial State Relationships:**  
   - **AB (K1):** Indirect (connected via D).  
   - **CD (K2):** Disconnected (no shared tracks).  
   - **BE (K3):** Indirect (connected via A and D).  

**Applicability:**  
- This rule applies to all button presses in the instance.  
- The initial state’s connectivity determines the effect of toggling. For example, pressing **K1 (AB)** adds a direct connection if absent (e.g., in the initial state), but removing it would disconnect A and B.  

**Unresolved Cases:**  
- **CD (K2):** The initial state’s absence of CD (and its removal in the first step) suggests ambiguity in how toggling interacts with other tracks. Further observations are needed to confirm if CD’s removal was intentional or an error.  
- **BE (K3):** While indirect in the initial state, the trajectory’s steps show BE being added later (e.g., step 3), which could alter connectivity.  

**Evidence:**  
- Trajectory **H14** confirms that pressing **K1** toggles AB, **K2** toggles CD, and **K3** toggles BE.  
- The initial state’s **AB** is indirect (via D), **CD** is disconnected, and **BE** is indirect (via A and D).  

**Note:** This skill assumes the button’s effect is deterministic and consistent across states, as stated in the problem. Discrepancies in steps (e.g., CD’s removal in the first step) may indicate errors in the trajectory or untested edge cases.

[reuse skill: track-toggle-and-connectivity-classification | when: button press action | provides: track toggling and connectivity classification]
