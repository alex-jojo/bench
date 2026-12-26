---
name: state-prediction-q06-h16
description: |
  Skill for Instance Q06
---

### Skill for Instance Q06

**Supported Rules:**
- **K3 (R):** When both red cards are in the right half (positions 4–6), rotate the right half left by one position.  
  - Example: In trajectory H16, pressing K3 with both red cards in the right half (e.g., `[G95, R29, R81]` → `[R29, R81, G95]`) confirms this rule.  

- **K2 (B):** When split (one blue card in the left half, one in the right), move the left blue card to the end of the right half and the right blue card to the end of the left half.  
  - Example: In H16, pressing K2 with blue cards at positions 1 and 4 (`[B65, R81, G88, B12, ...]` → `[R81, G88, B12, ..., B65]`) aligns with this behavior.  

- **K1 (G):** When split (one green card in the left half, one in the right), move the right green card to the front of the right half and the first element of the right half to the end.  
  - Example: In H16, pressing K1 with green cards at positions 2 and 5 (`[R81, G88, B12, R29, G95, ...]` → `[R81, G88, B12, B65, G95, R29]`) matches this rule.  

**Unresolved Cases:**
- Rules for **K1** (G) and **K2** (B) when both cards are in the same half (left or right) are untested in this trajectory.  
- No evidence for **K3** (R) when both red cards are in the left half.  

**Trajectory Evidence:**
- Confirmed by steps in H16 where the above rules consistently produced the observed state transitions.  
- Failed attempts (if any) are not present here, so untested rules remain plausible.  

**Action Applicability:**
- Use the above rules when the inspection color for the chosen key matches the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT).  
- Prioritize testing unconfirmed branches (e.g., K1/K2 with both cards in the same half) in future steps.
