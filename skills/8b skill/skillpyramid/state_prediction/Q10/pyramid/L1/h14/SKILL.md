---
name: state-prediction-q10-h14
description: |
  Skill for Q10 instance H14 using position-based card rearrangement
---

### Skill: State Prediction Q10 H14

**Purpose**  
Execute color-specific card rearrangements based on position cases using a shared atomic skill.

**When to Use**  
- When applying key presses for color-specific card movements in Q10 instance H14  
- When the queue contains two cards of the pressed key's color  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Key press (K1, K2, or K3) corresponding to a color (G, B, or R)  
- Card positions relative to the queue halves  

**Workflow**  
1. [reuse skill: position-based-card-rearrangement | when: color-specific position cases | provides: standardized card movement]  
2. Confirm the shared skill applies its position case rules for the target color (K1→G, K2→B, K3→R)  

**Verification**  
- Confirm card positions align with the shared skill's documented behavior  
- Validate that K1, K2, and K3 follow the atomic skill's case rules  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Output**  
- Updated queue state with cards rearranged per the position case rule
