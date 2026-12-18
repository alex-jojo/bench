---
name: state-prediction-q09-h19
description: |
  Skill: Rearrangement Rules for Keys Based on Color Positions (with shared logic reuse)
---

### Skill: Rearrangement Rules for Keys Based on Color Positions (with shared logic reuse)

#### **Rules for K1 (Red)**
- **BOTH_LEFT**: When both R cards are in positions 1–3, trigger the position-based-rearrangement framework with color R and case BOTH_LEFT.  
- **BOTH_RIGHT**: When both R cards are in positions 4–6, trigger the position-based-rearrangement framework with color R and case BOTH_RIGHT.  
- **SPLIT**: When one R card is in the left half (1–3) and one in the right (4–6), trigger the position-based-rearrangement framework with color R and case SPLIT.  

#### **Rules for K2 (Blue)**
- **BOTH_RIGHT**: When both B cards are in positions 4–6, trigger the position-based-rearrangement framework with color B and case BOTH_RIGHT.  
- **SPLIT**: When one B card is in the left half (1–3) and one in the right (4–6), trigger the position-based-rearrangement framework with color B and case SPLIT.  
- **BOTH_LEFT**: When both B cards are in positions 1–3, trigger the position-based-rearrangement framework with color B and case BOTH_LEFT.  

#### **Rules for K3 (Green)**
- **BOTH_LEFT**: When both G cards are in positions 1–3, trigger the position-based-rearrangement framework with color G and case BOTH_LEFT.  
- **SPLIT**: When one G card is in the left half (1–3) and one in the right (4–6), trigger the position-based-rearrangement framework with color G and case SPLIT.  
- **BOTH_RIGHT**: When both G cards are in positions 4–6, trigger the position-based-rearrangement framework with color G and case BOTH_RIGHT.  

#### **Observations and Limitations**
- **Confirmed Rules**: All cases for K1, K2, and K3 use the position-based-rearrangement framework for standardized movement.  
- **Unresolved Cases**: Specific movement logic for SPLIT and BOTH_LEFT/BOTH_RIGHT cases remains dependent on the framework's implementation.  
- **Key Constraints**: The same rearrangement rule applies for a given key and case. Unchanging queues after a press still cost an action.  

[reuse skill: position-based-rearrangement | when: identified color and case | provides: general position-based movement framework]
