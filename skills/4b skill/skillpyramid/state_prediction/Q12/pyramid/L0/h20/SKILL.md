---
name: state-prediction-q12-h20
description: |
  Supported Rules:
---

The skill identifies the rearrangement rules for keys K1, K2, and K3 based on the trajectory provided. Here's the breakdown:

### Supported Rules:
1. **K3 (R)**:
   - **BOTH_RIGHT**: Swap the first and last positions of the queue.  
     *Example*: In the first step, the queue before pressing K3 is `["G65", "G41", "B12", "R66", "R74", "B6"]`. After pressing K3, it becomes `["B6", "G41", "B12", "R66", "R74", "G65"]`. The first and last positions are swapped, and the two R cards remain in positions 4 and 5.

2. **K2 (G)**:
   - **BOTH_RIGHT**: Swap the two G cards with the first and last positions.  
     *Example*: In the fifth step, the queue before pressing K2 is `["R74", "B6", "B12", "G65", "R66", "G41"]`. After pressing K2, it becomes `["G65", "R74", "B6", "B12", "R66", "G41"]`. The G cards at positions 4 and 6 are swapped with the first and last positions.

3. **K1 (B)**:
   - **SPLIT**: Move the left B card to position 2, leaving the right B card in its original position.  
     *Example*: In the third step, the queue before pressing K1 is `["B6", "G41", "G65", "R66", "R74", "B12"]`. After pressing K1, it becomes `["R74", "B6", "G41", "G65", "R66", "B12"]`. The B card at position 1 (B6) moves to position 2, while the B card at position 6 (B12) remains.

### Unresolved Cases:
- **K1 (B)**: No explicit rule is provided for **BOTH_LEFT** or **BOTH_RIGHT** scenarios. The trajectory only includes one **SPLIT** case for K1.
- **K2 (G)**: The **BOTH_LEFT** case is not tested in the trajectory.
- **K3 (R)**: The **BOTH_LEFT** case is not tested in the trajectory.

### Key Observations:
- The rules for **K2 (G)** and **K3 (R)** in **BOTH_RIGHT** cases involve swapping the two cards of the inspected color with the first and last positions.  
- For **K1 (B)** in **SPLIT**, the left B card is moved to position 2, while the right B card remains.  
- The trajectory confirms that the rules apply consistently for the tested cases but leaves other scenarios unverified.

### Conclusion:
The rules are supported by the observed steps, but further testing is needed for untested cases (e.g., **K1 (B)** in **BOTH_LEFT** or **BOTH_RIGHT**, **K2 (G)** in **BOTH_LEFT**, and **K3 (R)** in **BOTH_LEFT**). The skill is based on the provided evidence and assumes consistency in the same key and case.
