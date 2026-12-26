---
name: state-prediction-r12-h16
description: |
  Predicts track state changes and station relationships after button presses using track-relationship-checker for classification
---

### Skill: Track State Predictor

**Purpose**  
Predict the track configuration and station relationships after a single button press by toggling the inspection_pair track and evaluating connectivity.

**When to Use**  
- When simulating button press effects on track maps  
- When analyzing station relationships pre- and post-toggling  

**Inputs / Expected Context**  
- Current map state (set of existing tracks)  
- Inspection pair (e.g., "AB", "CD", "BE")  
- Button action (K1, K2, or K3)  

**Workflow**  
1. **Track Toggle**:  
   - Pressing **K1 (AB)** toggles the AB track  
   - Pressing **K2 (CD)** toggles the CD track  
   - Pressing **K3 (BE)** toggles the BE track  
   - *Note: Trajectory data shows inconsistencies (e.g., K1 may add AE instead of AB)*  

2. **Relationship Classification**:  
   [reuse skill: track-relationship-checker | when: assessing station relationships | provides: direct/indirect/disconnected classification]  
   - Use the checker to determine the relationship between the inspection_pair stations in the modified map state  

3. **Result Determination**:  
   - If the classification matches the expected outcome (e.g., direct connection after adding BE), confirm the prediction  
   - If discrepancies exist (e.g., K3 adding AD instead of BE), flag as unresolved  

**Verification**  
- Cross-check the classification with the modified map state and inspection_pair  
- Validate against trajectory data for known cases (e.g., K2 adding CD reliably)  

**Constraints / Guardrails**  
- Assumes inspection_pairs are correct unless trajectory data contradicts them  
- Does not resolve ambiguities in track toggling behavior (e.g., K1's AE vs AB)  
- Requires accurate map state for reliable predictions  
- Relies on track-relationship-checker for connectivity classification  

**Output**  
- Updated track configuration after the button press  
- Classification of the inspection_pair stations (direct/indirect/disconnected)
