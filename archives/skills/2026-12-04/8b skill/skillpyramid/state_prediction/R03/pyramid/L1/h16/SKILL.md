---
name: state-prediction-r03-h16
description: |
  Determines relationship classification (direct/indirect/disconnected) between assigned pair before button press using track toggle mechanism
---

### Skill: Track Toggle and Relationship Classification

**Purpose**  
Determines the relationship classification (direct/indirect/disconnected) between the assigned station pair before a button press, using the track toggle mechanism to evaluate connectivity.

**When to Use**  
- When analyzing the state before a button press (K1, K2, or K3) to determine connectivity classification.  
- Supported by trajectory H16, where classification depends on the track's presence/absence before the toggle.  

**Inputs / Expected Context**  
- The button press action (K1, K2, or K3).  
- The current state of tracks in the map (presence/absence of AB, CD, BE).  

**Workflow**  
1. Identify the track assigned to the pressed button via `inspection_pairs` (e.g., K1 → AB, K2 → CD, K3 → BE).  
2. [reuse skill: track-toggle-mechanism | when: button press | provides: track toggle] to determine the track's current state (before toggle).  
3. Classify the relationship:  
   - **Direct** if the track exists in the current map.  
   - **Disconnected** if the track does not exist.  
   - **Indirect** if the track is absent but other paths exist (not evaluated by this skill).  

**Verification**  
- Confirm the classification matches the track's presence/absence in the current map state.  
- Ensure the toggle mechanism is correctly referenced and does not alter the state during classification.  

**Constraints / Guardrails**  
- Only evaluates direct connectivity (track presence/absence).  
- Does not account for indirect paths or complex map states.  
- Assumes the track toggle mechanism operates deterministically.  

**Output**  
- Classification of the assigned pair as **direct**, **disconnected**, or **indirect** (based on current map state).
