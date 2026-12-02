---
name: state-prediction-q07-h04
description: |
  Skill: Color-Specific Rearrangement Rules with Case Handling
---

### Skill: Color-Specific Rearrangement Rules with Case Handling

**Supported Rules:**
1. **BOTH_RIGHT (Color R):** Pressing **K2** swaps the two R cards from positions 4-6 to positions 3-5.  
   - *Example:* Initial R cards at positions 4 and 6 → after K2, they move to 3 and 5.  
   - *Applicability:* When both R cards are in the right half (positions 4-6).  

2. **SPLIT (Color B):** Pressing **K1** moves the right B card to the left half, swapping it with the card in position 3.  
   - *Example:* B cards at positions 1 and 4 → after K1, the B at position 4 moves to 3.  
   - *Applicability:* When one B card is in the left half (positions 1-3) and the other in the right half (positions 4-6).  

3. **SPLIT (Color G):** Pressing **K3** moves the right G card to the left half, swapping it with the card in position 3.  
   - *Example:* G cards at positions 2 and 6 → after K3, the G at position 6 moves to 3.  
   - *Applicability:* When one G card is in the left half (positions 1-3) and the other in the right half (positions 4-6).  

**Unresolved Cases:**  
- **BOTH_LEFT (Color R):** No evidence provided for this scenario.  
- **SPLIT (Other Color Combinations):** For example, if a color has one card in the left half and the other in the right, but not B or G.  
- **BOTH_LEFT (Other Colors):** Untested.  

**Evidence Basis:**  
- Trajectory **H04** demonstrates the effects of K1, K2, and K3 under BOTH_RIGHT and SPLIT conditions.  
- The terminal reward confirms the goal state is achieved via these rules.  

**Caveats:**  
- Rules assume consistent rearrangement logic for each color.  
- Unobserved cases (e.g., BOTH_LEFT for R or G) may behave differently.  

**Applicability:**  
Use these rules when the color of the key (K1: B, K2: R, K3: G) matches the target color, and the card positions fall into the specified cases.

## Workflow
1. [reuse skill: color-position-case-handling | when: determine case | provides: case and transformation]  
2. If the case is **BOTH_RIGHT** for color R:  
   - Swap the two R cards from positions 4-6 to positions 3-5.  
3. If the case is **SPLIT** for color B:  
   - Move the right B card to position 3, swapping with the card currently there.  
4. If the case is **SPLIT** for color G:  
   - Move the right G card to position 3, swapping with the card currently there.  

## Verification
- Confirm the case classification matches the observed card positions.  
- Validate the transformation aligns with the expected rules for the color and case.  

## Constraints / Guardrails
- Assumes consistent rearrangement rules for the same key and case across all instances.  
- Does not handle untested cases (e.g., K1 in BOTH_LEFT) without additional evidence.

## Output
- Updated queue state after applying the transformation based on the color and case.
