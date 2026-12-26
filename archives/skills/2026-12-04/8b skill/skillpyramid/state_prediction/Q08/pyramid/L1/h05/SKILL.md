---
name: state-prediction-q08-h05
description: |
  Skill: Rearrangement Rules for Key Presses in Q08 with position-case detection using shared logic
---

### Skill: Rearrangement Rules for Key Presses in Q08 with position-case detection

#### Supported Rules:
1. **K2 (R) - BOTH_RIGHT**: Move both R cards **left by one position**.  
   - *Example*: In step 1, R cards at positions 4 and 5 (BOTH_RIGHT) → moved to positions 3 and 4.  
   - *Unresolved*: Step 7 shows no change for R cards in BOTH_RIGHT, suggesting possible exceptions or alternative rules (e.g., swapping with adjacent cards).

2. **K1 (G) - SPLIT**: Swap the left G card with the card **immediately before it** and the right G card with the card **immediately after it**.  
   - *Example*: Step 2: G cards at positions 2 and 6 (SPLIT). After pressing K1, G41 (position 2) swaps with B58 (position 1), and G76 (position 6) swaps with B62 (position 5).  
   - *Unresolved*: Step 4 shows no effect for G cards in SPLIT, implying possible variability or context-dependent effects.

3. **K3 (B) - BOTH_LEFT**: Move both B cards **right by two positions**.  
   - *Example*: Step 3: B cards at positions 1 and 3 (BOTH_LEFT) → moved to positions 4 and 5.  
   - *Unresolved*: Step 5 shows no change for B cards in BOTH_LEFT, indicating possible exceptions.

#### Applicability:
- **BOTH_LEFT/BOTH_RIGHT/SPLIT cases** are determined by the initial positions of the target color's cards.  
- Key presses **always trigger rearrangement** regardless of whether the queue changes, as per the problem's "press that leaves the queue unchanged still costs one action."

#### Unresolved Cases:
- **K2 (R) in BOTH_RIGHT**: Step 7 contradicts the earlier rule (no change). Could involve swapping with adjacent cards or conditional logic based on other factors.  
- **K1 (G) in SPLIT**: Step 4 shows no effect, suggesting possible variability or alternative rules (e.g., swapping with non-target cards).  
- **K3 (B) in BOTH_LEFT**: Step 5 shows no change, hinting at potential exceptions or additional constraints.

#### Evidence:
- Trajectory H05 (ID: H05) demonstrates these rules through steps 1–7, achieving the goal within the budget.  
- Failed episodes (not shown) may provide further evidence for edge cases.  

## Workflow
1. **Detect Position Case**:  
   [reuse skill: detect-position-case-and-move | when: color and key press | provides: position case (BOTH_LEFT, BOTH_RIGHT, SPLIT)]  
   - Use the detected position case to determine movement rules.  

2. **Apply Key-Specific Movement**:  
   - **K2 (R) - BOTH_RIGHT**: Move both R cards left by one position.  
   - **K1 (G) - SPLIT**: Swap left G card with previous card, right G card with next card.  
   - **K3 (B) - BOTH_LEFT**: Move both B cards right by two positions.  

## Verification
- Confirm the movement aligns with the detected position case.  
- Ensure the queue state reflects the applied rearrangement.  

## Constraints / Guardrails
- Assumes exactly two cards of the target color exist in the queue.  
- Movement rules are task-specific and must be customized for each color/key pair.  

## Output
- Updated queue state after applying the position-case-specific movement.
