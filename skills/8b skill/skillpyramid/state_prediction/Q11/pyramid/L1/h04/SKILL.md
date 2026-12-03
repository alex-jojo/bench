---
name: state-prediction-q11-h04
description: |
  Skill: Color-Specific Swap with Position-Dependent Rules
---

# Skill: Color-Specific Swap with Position-Dependent Rules

**Supported Rules:**
- **K1 (R):** [reuse skill: color-position-swap | when: R cards are in SPLIT positions | provides: move right-half card to left half]  
- **K2 (G):** [reuse skill: color-position-swap | when: G cards are in SPLIT positions | provides: move right-half card to left half]  
- **K3 (B):** [reuse skill: color-position-swap | when: B cards are in BOTH_LEFT positions | provides: move both cards to right half]  

**Applicability:**
- Use **K1** for R cards in split positions.  
- Use **K2** for G cards in split positions (untested but inferred from trajectory).  
- Use **K3** for B cards in BOTH_LEFT positions.  

**Unresolved Cases:**
- The exact effect of **split** positions for K2 (G) remains unclear. The first step's outcome (R card swap) contradicts direct G card manipulation, suggesting potential ambiguity in the rule or a misinterpretation of the trajectory.

**Evidence:**
- Trajectory ID: H04  
- Final step (K1) confirms R split swap.  
- Step 2 (K3) confirms B BOTH_LEFT swap.  
- Step 1 (K2) shows indirect effect, leaving G split behavior unconfirmed.
