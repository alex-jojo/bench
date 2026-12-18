---
name: state-prediction-q04-h01
description: |
  Skill: Rearrangement Rules for K2 (G) and K3 (B) with split-case delegation
---

### Skill: Rearrangement Rules for K2 (G) and K3 (B)

#### Supported Rules
- **K3 (B) - BOTH_LEFT**:  
  When both B cards are in positions 1–3, pressing **K3** swaps their positions, moving the left B card to the front (position 1) and the right B card to the next available position in the left half.  
  **Example**:  
  - Before: `["B54", "B18", ...]` (positions 2 and 3) → After: `["B18", "B54", ...]` (positions 1 and 3).  
  - Pressing again: `["B54", "B18", ...]` (positions 1 and 2).  

- **K2 (G) - BOTH_RIGHT**:  
  When both G cards are in positions 4–6, pressing **K2** moves the left G card to the front (position 1) and the right G card to position 5. Subsequent presses shift the G card in position 5 to position 4, and so on.  
  **Example**:  
  - Before: `["G23", "G93", ...]` (positions 4 and 6) → After: `["G93", "G23", ...]` (positions 1 and 5).  
  - Pressing again: `["G93", "G23", ...]` (positions 1 and 4).  

#### Applicability
- **K3 (B)**: Applies only when both B cards are in the left half (positions 1–3).  
- **K2 (G)**: Applies only when both G cards are in the right half (positions 4–6).  

#### Unresolved Cases
- **SPLIT** (one card in each half):  
  [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case detected | provides: relocates right card to left half]  
- **K3 (B) - BOTH_RIGHT**: Untested; the trajectory does not include such scenarios.  
- **K2 (G) - BOTH_LEFT**: Untested; the trajectory does not include such scenarios.  

#### Evidence
- **Trajectory H01** confirms the rules for K3 (B) in BOTH_LEFT and K2 (G) in BOTH_RIGHT.  
- The terminal reward (1) validates that the sequence of presses achieves the goal state.
