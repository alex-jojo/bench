---
name: state-prediction-q04-h20
description: |
  Skill: Rearrangement Rules for Keys K2 and K3 with Split Case Reuse
---

### Skill: Rearrangement Rules for Keys K2 and K3 with Split Case Reuse  

**Supported Rules:**  
- **K3 (B)**:  
  - **BOTH_LEFT**: Shift both B cards right by one position (e.g., positions 1-2 → 2-3).  
  - **BOTH_RIGHT**: Shift both B cards left by one position (e.g., positions 4-6 → 3-5).  
  - **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case | provides: relocating right card to left half].  

- **K2 (G)**:  
  - **SPLIT**: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case | provides: relocating right card to left half].  
  - **BOTH_LEFT** and **BOTH_RIGHT**: Behavior remains unresolved.  

**Applicability & Evidence:**  
- **K3 (B)** rules are validated in Trajectory H20:  
  - Step 1: Both B cards in left half (positions 1-2) → shifted to 2-3.  
  - Step 4: Both B cards in right half (positions 4-6) → shifted to 3-5.  
- **K2 (G)** split rule is validated in Trajectory H20:  
  - Step 2: Split G cards (positions 1 and 4) → moved to 1 and 3.  

**Unresolved Cases:**  
- **K3 (B)**: No evidence for **SPLIT** behavior.  
- **K2 (G)**: No evidence for **BOTH_LEFT** or **BOTH_RIGHT** behavior.  
- **K1 (R)**: No steps observed.  

**Notes:**  
- Pressing a key even when the queue remains unchanged costs an action.  
- The terminal reward (0) indicates the goal state was not achieved within the budget.  

**Citations:**  
- Trajectory H20: Steps 1, 2, 4 (K3 and K2 effects).  
- Unresolved cases require further exploration.

## Workflow
1. For **K3 (B)** in **BOTH_LEFT** cases: Shift both B cards right by one position.  
2. For **K3 (B)** in **BOTH_RIGHT** cases: Shift both B cards left by one position.  
3. For **K3 (B)** in **SPLIT** cases: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case | provides: relocating right card to left half].  
4. For **K2 (G)** in **SPLIT** cases: [reuse skill: move-right-card-to-left-half-in-split-cases | when: split case | provides: relocating right card to left half].  
5. For **K2 (G)** in **BOTH_LEFT** or **BOTH_RIGHT** cases: Behavior remains unresolved.  

## Constraints / Guardrails
- Only applicable during defined cases (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- Unresolved cases require further exploration.  
- Reuse of `move-right-card-to-left-half-in-split-cases` assumes valid split case parameters.  

## Output
- Updated queue state based on defined rules for K2 and K3.  
- Reuse of atomic operation for split case handling.
