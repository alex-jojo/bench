---
name: state-prediction-q11-h05
description: |
  Skill: Rearrangement Rules for Keys Based on Card Color and Position Cases
---

### Skill: Rearrangement Rules for Keys Based on Card Color and Position Cases

#### **Rules for K1 (Red):**
- **BOTH_RIGHT**: Swap the rightmost red card with position 2.  
  - *Example*: In step 1, R69 (position 5) moves to position 2, while R12 (position 4) remains.  
- **BOTH_LEFT**: Swap the second red card with position 6.  
  - *Example*: In step 8, R12 (position 3) moves to position 6.  
- **Unresolved**: No observed SPLIT case for K1.

#### **Rules for K2 (Green):**
- **BOTH_LEFT**: Swap the second green card with position 5.  
  - *Example*: In step 2, G71 (position 2) stays, while G38 (position 3) moves to position 5.  
  - *Example*: In step 5, G38 (position 3) moves to position 6.  
- **Unresolved**: No observed SPLIT or BOTH_RIGHT cases for K2.

#### **Rules for K3 (Blue):**
- **SPLIT**: Move the right blue card to position 3.  
  - *Example*: In step 3, B61 (position 4) moves to position 3.  
- **BOTH_LEFT**: Swap the first blue card with position 4.  
  - *Example*: In step 4, B68 (position 1) moves to position 4.  
- **BOTH_RIGHT**: No change (no observed effect).  
  - *Example*: In step 6, B61 (position 4) and B68 (position 5) remain unchanged.  

#### **Observations and Limitations:**
- **K1** and **K3** rules are supported by multiple instances, but **K2** lacks SPLIT/BOTH_RIGHT cases.  
- **K3** in BOTH_RIGHT may have no effect, but this is untested.  
- The trajectory ends without reaching the goal, so rules are inferred from observed transitions, not final state.  

#### **Applicability:**
- Use these rules for rearrangement based on the color and position cases. Unresolved cases (e.g., K2's BOTH_RIGHT) require further testing.  
- Always check the card positions before and after each press to apply the correct rule.
