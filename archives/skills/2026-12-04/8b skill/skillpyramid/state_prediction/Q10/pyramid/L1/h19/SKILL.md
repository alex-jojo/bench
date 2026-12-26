---
name: state-prediction-q10-h19
description: |
  Skill: Split Case Rearrangement Rule for K1 and K3 with Reuse of Position-Based Logic
---

### Skill: Split Case Rearrangement Rule for K1 and K3 with Reuse of Position-Based Logic

**Purpose**  
Handle split case card movements for K1 (Green) and K3 (Red) by delegating to a reusable position-based rearrangement skill.

**When to Use**  
- When pressing K1 (Green) or K3 (Red) for a color with a split distribution (one card in each half)  
- When the queue contains exactly two cards of the target color  

**Inputs / Expected Context**  
- Queue state with six distinct cards  
- Color assigned to the pressed key (K1: G, K3: R)  
- Card positions relative to the queue halves  

**Workflow**  
1. Identify both cards of the target color in the queue.  
2. Determine their position case:  
   - **SPLIT**: One card in 1–3, one in 4–6  
3. [reuse skill: position-based-card-rearrangement | when: split case | provides: left card moved to right half]  
   - For K1 (Green): Apply the shared split rule (left card moves to right half, right card stays)  
   - For K3 (Red): Apply the shared split rule (left card moves to right half, right card stays)  

**Verification**  
- Confirm card positions change according to the split rule  
- Ensure the same key-case pair follows the same rearrangement logic  

**Constraints / Guardrails**  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  

**Output**  
- Updated queue state with cards rearranged per the split rule
