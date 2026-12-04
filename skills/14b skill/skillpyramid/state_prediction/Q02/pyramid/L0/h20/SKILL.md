---
name: state-prediction-q02-h20
description: |
  Provisional Skill for Instance Q02
---

### Provisional Skill for Instance Q02

**Key Rules Observed:**

1. **K2 (G) - Both Left (Positions 1–3):**  
   - *Effect:* Moves both green cards to the front in their original order.  
   - *Example:* Trajectory H20, Step 1: `[G81, B33, G72, ...]` → `[G81, G72, ...]` after pressing K2.  
   - *Unresolved:* No effect when green cards are split (e.g., Step 6: `[G72, ..., G81]` → unchanged after K2 press).

2. **K1 (B) - Both Right (Positions 4–6):**  
   - *Effect:* Moves both blue cards left by one position, with the card previously in position 3 (or 6) shifting to the end.  
   - *Examples:*  
     - Step 2: `[..., R74, R32, B80, B33]` → `[..., R32, B80, B33, R74]` after K1.  
     - Step 3: `[..., B80, B33, R74]` → `[..., B80, B33, R74]` (but R32 moved to end).  
   - *Unresolved:* Behavior when blue cards are split (e.g., Step 5: `[B33, ..., B80]` → ambiguous outcome).

3. **K3 (R) - Both Right (Positions 4–6):**  
   - *Unresolved:* No consistent pattern observed. Step 4 shows a dramatic rearrangement, but causality is unclear (e.g., `[..., R74, R32]` → `[B33, G72, ..., R74, R32]` after K3 press).  

**Applicability:**  
- Use K2 to prioritize green cards when both are in the left half.  
- Use K1 to shift blue cards left when both are in the right half.  
- Avoid K3 for now due to insufficient evidence.  

**Unresolved Cases:**  
- Split configurations for all keys (e.g., K1 with split blue cards in Step 5).  
- K3’s behavior when both red cards are in the right half.  

**Trajectory Evidence:**  
- H20 Steps 1–3 (K2, K1) confirm the observed rules.  
- H20 Step 6 (K2) and Step 4 (K3) highlight untested scenarios.
