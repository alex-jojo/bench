---
name: state-prediction-q10-h11
description: |
  Skill for applying position-based card rearrangement via color-key presses with reuse of atomic rules
---

### Skill: Card Rearrangement via Color-Key Presses with Reuse

**Supported Rules:**  
- **K1 (Green, G):**  
  - [reuse skill: position-based-card-rearrangement | when: G cards in SPLIT | provides: left-to-right half movement]  
  - **Applicability:** Observed in trajectory H11 (step 1).  

- **K3 (Red, R):**  
  - [reuse skill: position-based-card-rearrangement | when: R cards in BOTH_RIGHT | provides: right-to-left half movement]  
  - **Applicability:** Observed in trajectory H11 (step 2).  

- **K2 (Blue, B):**  
  - [reuse skill: position-based-card-rearrangement | when: B cards in SPLIT | provides: left-to-right half movement]  
  - **Applicability:** Observed in trajectory H11 (steps 3 and 4).  

**Applicability Notes:**  
- The sequence **K1 → K3 → K2 → K2** in trajectory H11 successfully solves the goal, leveraging the position-based rules from the reused skill.  
- **Untested Possibilities:**  
  - Whether the same key press rule applies consistently across all SPLIT cases.  
  - Whether BOTH_LEFT/BOTH_RIGHT cases follow symmetric patterns.  
- **Evidence Rules Out:**  
  - Direct swapping of cards does not align with observed after-states.  
  - Fixed movement rules are inconsistent with data.  

**Citations:**  
- Trajectory H11 (steps 1–4) demonstrates the rules for K1, K3, and K2 in their respective cases.  
- The terminal reward (1) confirms the effectiveness of the sequence under the given rules.

## Purpose  
Apply position-based card rearrangement rules via color-key presses using a reusable atomic skill for standardized movement logic.

## When to Use  
- When a key (K1/K2/K3) is pressed for a color with two cards in the queue  
- When the cards are in BOTH_LEFT (positions 1–3), BOTH_RIGHT (positions 4–6), or SPLIT (one in each half)  

## Inputs / Expected Context  
- Queue state with six distinct cards  
- Target color (derived from key press: K1→G, K2→B, K3→R)  
- Card positions relative to the queue halves  

## Workflow  
1. Detect the target color based on the pressed key (K1→G, K2→B, K3→R).  
2. Identify both cards of the target color in the queue.  
3. Determine their position case: BOTH_LEFT, BOTH_RIGHT, or SPLIT.  
4. Trigger the appropriate position-based-card-rearrangement via reuse:  
   - Use [reuse skill: position-based-card-rearrangement | when: <color> cards in <case>]  

## Verification  
- Confirm card positions change according to the case rule  
- Ensure the same key-case pair follows the same rearrangement logic  

## Constraints / Guardrails  
- Requires exactly two cards of the target color in the queue  
- Does not handle card swaps beyond the defined cases  
- Assumes consistent behavior for the same key-case pair  
- Relies on the position-based-card-rearrangement skill's constraints for validity  

## Output  
- Updated queue state with cards rearranged per the position case rule
