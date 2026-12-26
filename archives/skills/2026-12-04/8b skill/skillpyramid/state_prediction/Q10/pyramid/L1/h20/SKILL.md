---
name: state-prediction-q10-h20
description: |
  Skill for applying position-based card rearrangement rules based on color-key mappings (K1/G, K2/B, K3/R)
---

### Skill: Color-Key Based Card Rearrangement

**Purpose**  
Apply position-dependent card swaps using the atomic `position-based-card-rearrangement` skill for color-key mappings (K1/G, K2/B, K3/R).

**When to Use**  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT, BOTH_RIGHT, or SPLIT position cases  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Target color (K1→G, K2→B, K3→R)  
- Card positions relative to the queue halves  

**Workflow**  
1. **K1 (Green - G):**  
   - **Case: BOTH_LEFT** (both G cards in positions 1–3):  
     - [reuse skill: position-based-card-rearrangement | when: BOTH_LEFT | provides: position-dependent swap]  
   - **Case: SPLIT** (one G card in left half, one in right half):  
     - [reuse skill: position-based-card-rearrangement | when: SPLIT | provides: position-dependent swap]  

2. **K2 (Blue - B):**  
   - **Case: SPLIT** (one B card in left half, one in right half):  
     - [reuse skill: position-based-card-rearrangement | when: SPLIT | provides: position-dependent swap]  

3. **K3 (Red - R):**  
   - **Case: BOTH_LEFT** (both R cards in positions 1–3):  
     - [reuse skill: position-based-card-rearrangement | when: BOTH_LEFT | provides: position-dependent swap]  

**Verification**  
- Confirm card positions change according to the case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Observations**  
- The rules apply consistently for the tested cases.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but the steps demonstrate valid rearrangements.  
- Alternative explanations (e.g., different swap logic) are not ruled out for untested cases.  

**Applicability**  
Use these rules for **BOTH_LEFT** (K1/G, K3/R) and **SPLIT** (K2/B) scenarios. Avoid applying them to untested cases (e.g., BOTH_RIGHT).
