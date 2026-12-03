---
name: state-prediction-q11-h11
description: |
  Skill for Q11 instance using color-position-swap for card movement
---

### Provisional Skill for Instance Q11

**Purpose**  
Execute specific card rearrangements using the atomic color-position-swap skill based on key presses and color states.

**When to Use**  
- When handling trajectory H11's recorded conditions with K1/R, K2/G, and K3/B keys.  
- When the color-position-swap skill's rules apply to the current queue state.  

**Inputs / Expected Context**  
- The queue of six distinct cards with IDs.  
- The color assigned to the key (K1/R, K2/G, K3/B).  
- The current positions of both cards of the assigned color.  

**Workflow**  
1. **K1 (R) - BOTH_RIGHT**:  
   [reuse skill: color-position-swap | when: both R cards in positions 4–6 | provides: move both to left half]  
   - Trigger color-position-swap to move both R cards to positions 1–3 while preserving their original order.  
   - *Evidence:* Trajectory H11, Step 1: R28 (pos 4) and R32 (pos 5) move to left half.  

2. **K3 (B) - SPLIT**:  
   [reuse skill: color-position-swap | when: B cards split (one in each half) | provides: move right B card to left half]  
   - Trigger color-position-swap to move the right B card (pos 6) to position 3 (left of B34 at pos 1).  
   - *Evidence:* Trajectory H11, Step 3: B59 (pos 6) moves to pos 3.  

3. **K2 (G) - SPLIT**:  
   [reuse skill: color-position-swap | when: G cards split (one in each half) | provides: move right G card to left half]  
   - Trigger color-position-swap to move the right G card (pos 5) to position 3 (left of G26 at pos 3).  
   - *Evidence:* Trajectory H11, Step 2: G18 (pos 5) moves to pos 3, causing non-G cards at pos 4 and 6 to swap.  

**Verification**  
- Confirm card positions match the color-position-swap rules for the specified color and state.  
- Validate that movement preserves order and adheres to atomic skill constraints.  

**Constraints / Guardrails**  
- Depends on color-position-swap for movement logic.  
- Assumes two distinct cards of the assigned color are present.  
- Does not handle untested cases like K1 (R) - SPLIT or K3 (B) - BOTH_LEFT/BOTH_RIGHT.  

**Output**  
- The queue with cards rearranged according to color-position-swap rules for the specified key and state.
