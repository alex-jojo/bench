---
name: state-prediction-q12-h12
description: |
  Skill: Key Press Effects Based on Color Distribution
---

### Skill: Key Press Effects Based on Color Distribution

#### Supported Rules:
1. **K1 (Blue) - BOTH_RIGHT**:  
   When both blue cards are in positions 4–6 (right half), pressing K1 moves them to positions 3–5 (left half).  
   *Evidence*: Step 1: Blue cards at positions 4 (B68) and 6 (B4) → after pressing K1, they are at positions 3 (B68) and 5 (B4).  

2. **K3 (Red) - BOTH_LEFT**:  
   When both red cards are in positions 1–3 (left half), pressing K3 swaps their positions.  
   *Evidence*: Step 4: Red cards at positions 1 (R90) and 3 (R36) → after pressing K3, they are at positions 2 (R90) and 1 (R36).  

3. **K2 (Green) - SPLIT**:  
   When green cards are split (one in left, one in right), pressing K2 does not alter their positions.  
   *Evidence*: Step 3: Green cards at positions 2 (G25) and 5 (G36) → after pressing K2, their positions remain unchanged.  

#### Unresolved Cases:
- **K3 (Red) - BOTH_RIGHT**:  
  No evidence exists for this case. The rule for red cards in the right half is untested.  
- **K1 (Blue) - SPLIT**:  
  No evidence exists for this case. The rule for blue cards split across halves is untested.  
- **K2 (Green) - BOTH_LEFT or BOTH_RIGHT**:  
  No evidence exists for these cases. The rule for green cards in monochromatic halves is untested.  

#### Applicability:  
These rules apply only to the observed cases in the trajectory. Other scenarios (e.g., K3 in BOTH_RIGHT) may behave differently.  
**Trajectory ID**: H12  
**Terminal Reward**: 1 (goal achieved within budget).  

#### Note:  
The skill assumes that the same rearrangement rule is applied consistently for a given key and case. Alternative explanations (e.g., different swapping patterns) are possible but not ruled out by the evidence.
