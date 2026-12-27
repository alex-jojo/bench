<trajectory_skill id="H01">


**Skill Output:**

The observed rules for key presses are as follows:  
- **K1 (G)**: When both G cards are in **BOTH_RIGHT** (positions 4–6), swap them.  
- **K2 (B)**: When both B cards are in **SPLIT** (one in each half), swap them.  
- **K3 (R)**: When both R cards are in **BOTH_LEFT** (positions 1–3), move the left R card to the end (position 6) and the right R card to position 2.  

**Applicability:**  
- **K1** swaps G cards in BOTH_RIGHT.  
- **K2** swaps B cards in SPLIT.  
- **K3** moves R cards in BOTH_LEFT to specific positions.  

**Unresolved Cases:**  
- For **K3**, when R cards are in **SPLIT**, the rule is not explicitly defined in the provided data. The trajectory shows no change in such cases (e.g., step 4), suggesting the rule may be to do nothing or apply a different logic not observed.  
- The rule for **SPLIT** with K3 is untested in this instance.  

**Evidence:**  
- **K1** swaps G cards in BOTH_RIGHT (step 2).  
- **K2** swaps B cards in SPLIT (steps 1 and 5).  
- **K3** moves R cards in BOTH_LEFT (step 3).  

**Terminal Outcome:**  
The goal is achieved within the budget, confirming the rules apply correctly in this instance.
</trajectory_skill>

<trajectory_skill id="H02">


**Skill Output:**  
The supported rules for key presses are:  
- **K1 (G) in BOTH_LEFT**: Move the leftmost G card to the front (e.g., in step 4, G2 moved from position 3 to 1).  
- **K2 (B) in BOTH_RIGHT**: Move the leftmost B card to the front (e.g., in step 1, B23 moved from position 4 to 1).  
- **K3 (R) in SPLIT**: Move the left R card to the right half (e.g., in step 2, R38 moved from position 3 to 4).  
- **K3 (R) in BOTH_RIGHT**: No change (e.g., in step 3, R cards remained at positions 4 and 5).  

**Unresolved Cases:**  
- **K2 (B) in SPLIT** or **BOTH_LEFT**: No evidence from trajectories.  
- **K3 (R) in BOTH_LEFT**: No evidence from trajectories.  

**Observations:**  
- Trajectory H02 (steps 1–5) confirms the rules for K1, K2, and K3 in specific branches.  
- The terminal reward of 0 indicates the goal state was not reached within the budget, but individual steps followed the identified rules.  

**Applicability:**  
Rules apply based on the color’s inspection (K1: G, K2: B, K3: R) and the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT). Unresolved cases require further testing.
</trajectory_skill>

<trajectory_skill id="H12">


**Skill Output:**

The supported rules for key presses are as follows:

1. **K2 (Blue, B):**  
   - **Split (BOTH_LEFT/RIGHT):** When the two blue cards are split (one in each half), the **left card is moved to the front**, and the **right card remains in its original position**.  
   - **Both in Left Half (BOTH_LEFT):** When both blue cards are in the first half, the **right card is moved to the end of the queue**.  
   - **Both in Right Half (BOTH_RIGHT):** No change (cards remain in their positions).  

2. **K3 (Red, R):**  
   - **Split (BOTH_LEFT/RIGHT):** When the two red cards are split, the **left card moves to the right**, and the **right card moves to the next position** (e.g., R25 → position 4, R37 → position 5).  
   - **Both in Right Half (BOTH_RIGHT):** No change (cards remain in their positions).  

3. **K1 (Green, G):**  
   - **Both in Left Half (BOTH_LEFT):** When both green cards are in the first half, they are **moved to the right half** (e.g., G19 and G26 shift to positions 3 and 4).  
   - **Both in Right Half (BOTH_RIGHT):** When both green cards are in the second half, they are **moved to the front of the queue** (e.g., G19 and G26 shift to positions 1 and 4).  

**Unresolved Cases:**  
- **K3 (Red):** When both red cards are in the right half, the rule is unclear (no change in the example, but this could be a special case).  
- **K2 (Blue):** When both blue cards are in the right half, the rule is not explicitly defined in the provided data.  

**Evidence from Trajectory H12:**  
- The final goal state is achieved with a budget of 7, confirming that the rules for K1 (green) in the right half and K2 (blue) in the left half are correctly applied.  
- The split cases for K2 and K3 show consistent movement patterns, while the both-in-right-half cases for K3 and K2 remain untested.  

**Conclusion:**  
The rules for K1, K2, and K3 are supported by the trajectory data, but some edge cases (e.g., both cards in the right half for K2 and K3) require further validation. The skill is based on the observed patterns in the provided steps.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill Output

**Rules Supported:**

1. **K1 (G):**  
   - **Branch:** SPLIT → Move both G cards to the **left half** (positions 1–3).  
   - **Applicability:** When the two G cards are split (one in left half, one in right half), they are rearranged to the left half.  
   - **Example:** In step 3, G cards at positions 1 (left) and 4 (right) were split. After pressing K1, they moved to positions 2 and 3 (both left).

2. **K2 (B):**  
   - **Branch:** SPLIT → Move both B cards to the **right half** (positions 4–6).  
   - **Applicability:** When the two B cards are split (one in left half, one in right half), they are rearranged to the right half.  
   - **Example:** In step 2, B cards at positions 2 (left) and 6 (right) were split. After pressing K2, they moved to positions 5 and 6 (both right).

3. **K3 (R):**  
   - **Branch:** BOTH_RIGHT → No change.  
   - **Applicability:** When both R cards are in the right half (positions 4–6), the queue remains unchanged.  
   - **Example:** In step 6, R cards at positions 4 and 5 (both right) were unchanged after pressing K3.

**Unresolved Cases:**  
- **K1 (G):** If both G cards are in the left half (positions 1–3), the rule is not tested.  
- **K2 (B):** If both B cards are in the left half, the rule is not tested.  
- **K3 (R):** If both R cards are in the left half, the rule is not tested.  

**Evidence:**  
- Trajectory ID: H17.  
- Terminal reward confirms the goal was reached within the budget, suggesting the rules above correctly guided the final steps.  
- All tested cases (split and both-right) align with the derived rules.  

**Conclusion:**  
The rules for K1 (G) and K2 (B) are confirmed for split cases, while K3 (R) remains unchanged when both cards are in the right half. Other cases require further testing.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill Output

**Rules Supported:**

1. **K1 (Green):**  
   - **BOTH_LEFT:** When both Green cards are in positions 1–3, they are swapped with the two cards in positions 4–6.  
   - **Example:** Initial queue: `["G88", "B47", "G7", "B40", "R40", "R41"]` → After K1 press: `["R41", "G88", "B47", "G7", "B40", "R40"]`.  
   - **Observation:** Green cards (G88 and G7) move to positions 2 and 4, swapping with right-half cards (R41 and B40).  

2. **K2 (Blue):**  
   - **SPLIT:** When one Blue card is in positions 1–3 and the other in 4–6, they are swapped with the middle cards (positions 3 and 4).  
   - **Example:** Before: `["R41", "B47", "G7", "B40", "R40", "G88"]` → After K2 press: `["R41", "G7", "B40", "R40", "G88", "B47"]`.  
   - **Observation:** Blue cards (B47 and B40) swap with middle cards (G7 and R40).  

3. **K3 (Red):**  
   - **SPLIT:** When one Red card is in positions 1–3 and the other in 4–6, the left card moves to the right half, and the right card moves to the first half.  
   - **Example:** Before: `["R41", "B40", "R40", "G88", "B47", "G7"]` → After K3 press: `["B40", "R40", "G88", "B47", "G7", "R41"]`.  
   - **Observation:** Red cards (R41 and R40) move to positions 6 and 2, swapping halves.  

**Unresolved Cases:**  
- **K2 (Blue):** In step 3, Blue cards (B47 and B40) move from positions 2 and 4 to 6 and 3. This contradicts the SPLIT rule, suggesting a possible variation in rule application.  
- **K3 (Red):** In step 5, Red cards (R41 and R40) move from positions 1 and 4 to 6 and 2, which aligns with the SPLIT rule but requires further validation.  

**Conclusion:**  
The rules for K1, K2, and K3 are consistent with the observed behavior for BOTH_LEFT and SPLIT cases. However, the inconsistency in K2's step 3 indicates a potential edge case or alternative rule that requires further evidence. The skill is based on the provided trajectories and the assumption that the same rule applies for the same key and case.
</trajectory_skill>