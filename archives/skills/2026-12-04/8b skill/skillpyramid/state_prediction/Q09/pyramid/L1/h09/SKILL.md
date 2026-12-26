---
name: state-prediction-q09-h09
description: |
  Color-Specific Position Rearrangement with Reuse
---

### Skill: Color-Specific Position Rearrangement with Reuse

**Supported Rules:**  
- **K1 (R):** When both R cards are in the right half (BOTH_RIGHT), pressing K1 moves them to split positions (SPLIT).  
- **K2 (B):** When both B cards are in the left half (BOTH_LEFT), pressing K2 moves them to the right half (BOTH_RIGHT).  
- **K3 (G):** When G cards are split (SPLIT), pressing K3 moves them to the left half (BOTH_LEFT).  

**Applicability:**  
- These rules apply when the two cards of the color are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).  
- The effect of pressing a key depends on the initial arrangement of the color's cards in the queue.  

**Unresolved Cases:**  
- **K1 (R) when split (SPLIT):** The trajectory does not provide evidence of how K1 affects split G cards.  
- **K3 (G) when in the right half (BOTH_RIGHT):** The effect of pressing K3 on both G cards in the right half is untested.  

**Observations:**  
- In **H09**, pressing K1 (R) when both R cards are in the right half (BOTH_RIGHT) resulted in a split (SPLIT).  
- Pressing K2 (B) when both B cards are in the left half (BOTH_LEFT) moved them to the right half (BOTH_RIGHT).  
- Pressing K3 (G) when G cards are split (SPLIT) moved them to the left half (BOTH_LEFT).  

**Note:** The skill delegates position state detection and movement logic to a reusable atomic skill.  

### Workflow  
1. **Determine Position State and Apply Movement**:  
   - Use [reuse skill: card-position-state-and-movement | when: key press requires position-based rearrangement | provides: card position state and movement rules].  
   - Pass key (K1/K2/K3), color (R/B/G), and current card positions as inputs.  

**Verification**  
- Confirm the queue state after movement matches the expected rearrangement based on the key and state.  

**Constraints / Guardrails**  
- Assumes the same key and case use consistent rules.  
- No effect if cards are already in target positions (e.g., K3 in step 4).  

**Output**  
- Updated queue state after applying the movement rule for the key and state.
