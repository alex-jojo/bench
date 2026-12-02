---
name: state-prediction-r04-h16
description: |
  **Skill Output:**
---

**Skill Output:**  
The button press for a pair adds the track if the pair is **disconnected** or **indirectly connected**, and removes the track if the pair is **directly connected**. This rule is supported by the trajectory `H16` steps:  
- **K1 (AB)**: Added when disconnected (step 1, step 8) or indirectly connected (step 4). Removed when directly connected (step 5).  
- **K2 (CD)**: Added when disconnected (step 3). Removed when directly connected (step 6).  
- **K3 (BE)**: Added when indirectly connected (step 4, step 7). Removed when directly connected (step 2).  

**Supported Rules:**  
1. **Button Action Based on Pair State**:  
   - Pressing a button for a pair adds/removes the track depending on whether the pair is **disconnected**, **indirectly connected**, or **directly connected**.  
   - **Disconnection/Indirect Connection → Add Track**.  
   - **Direct Connection → Remove Track**.  

**Unresolved Cases:**  
- If a pair is **indirectly connected** but the track is already present, the button press would **remove** it (e.g., step 2: BE is directly connected, so it is removed).  
- If a pair is **indirectly connected** but the track is not present, the button press adds it (e.g., step 4: BE is indirectly connected, so it is added).  

**Observations:**  
- The trajectory `H16` confirms that the button’s effect is deterministic based on the pair’s current connectivity state.  
- The classification of pairs (direct/indirect/disconnected) is determined by the **current track map**, not prior steps.  

**Applicability:**  
This rule applies to all button presses in the instance, as evidenced by the consistent behavior in the trajectory. No conflicting cases exist in the provided data.
