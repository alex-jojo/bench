---
name: state-prediction-q02-h10
description: |
  **Skill Output:**
---

**Skill Output:**  
Pressing a key moves the left card of the inspected color to the front of the queue.  

**Supported Rules:**  
1. **Color Inspection and Rearrangement:** When a key (K1, K2, or K3) is pressed, the two cards of the inspected color are identified. If they are split (one in each half), the left card is moved to the front. If both are in the right half, the left card is moved to the front. If both are in the left half, the left card is moved to the front (though this case is not observed in the trajectory).  

2. **Consistency of Action:** The same key and case (e.g., K1 with B cards) always apply the same rearrangement rule (moving the left card to the front).  

**Unresolved Cases:**  
- The rule does not specify behavior when both cards are in the left half (e.g., positions 1–3). This scenario is not tested in the provided trajectory.  
- The effect of pressing a key when the two cards are in the right half (e.g., K3 with R cards) is to move the left card to the front, but this action may not always result in the queue reaching the goal (as seen in the trajectory, where the budget is exhausted without achieving the target).  

**Evidence:**  
- **Trajectory H10:**  
  - Pressing **K3 (R)** with both cards in the right half (positions 4 and 6) moves the left R card (R98) to the front.  
  - Pressing **K1 (B)** with split cards (positions 3 and 4) moves the left B card (B64) to the front.  
  - Pressing **K1 (B)** again with split cards (positions 1 and 4) moves the left B card (B13) to the front (no change).  
  - Pressing **K1 (B)** again with both cards in the left half (positions 1 and 2) has no effect.  

**Untested Possibility:**  
- The action could involve swapping both cards of the color (e.g., swapping R98 and R93 in the first step), but this is ruled out by the observed outcome (R98 moves to the front, not swapped).  

**Conclusion:**  
The skill is validated by the consistent movement of the left card of the inspected color to the front, supported by the trajectory. Unresolved cases include the behavior when both cards are in the left half and the possibility of swapping cards.
