<trajectory_skill id="H09">


**Skill Extracted:**  
Pressing a key with a color swaps the two cards of that color if they are in the same half (BOTH_LEFT or BOTH_RIGHT). If the cards are split (one in each half), the second card of the color is moved to the end of the queue. This rule applies consistently for all keys (K1, K2, K3) based on the observed steps.  

**Supported Rules:**  
1. **Same Half (BOTH_LEFT/BOTH_RIGHT):** Swap the two cards of the color.  
   - Example: K1 (R) swaps R14 (4) and R38 (6) in step 2.  
   - Example: K2 (B) swaps B22 (2) and B68 (6) in step 4.  

2. **Split (SPLIT):** Move the second card of the color to the end of the queue.  
   - Example: K3 (G) moves G13 (5) to the end in step 1.  
   - Example: K1 (R) moves R14 (6) to the end in step 3.  

**Unresolved Cases:**  
- Step 6 (K3, G): Cards G13 (2) and G14 (6) are split, but the action moves G13 to position 3 instead of the end. This contradicts the "move second card to end" rule.  
- Step 7 (K1, R): Cards R14 (3) and R38 (4) are split, but the action swaps them to positions 1 and 4, not following the "move second to end" rule.  

**Evidence:**  
- Trajectory ID H09, steps 1, 2, 4, 6, 7.  
- Final state matches the goal, confirming the rule applies in some cases but not all.  

**Alternative Explanation:**  
The rule may vary based on the key’s color, but the provided steps do not fully support a consistent pattern. The skill is based on majority evidence, with exceptions noted.
</trajectory_skill>

<trajectory_skill id="H11">


**Skill Output:**  
When pressing a key, identify the two cards of the color assigned to the key. If both are in the **left half** (positions 1–3), **swap them**. If both are in the **right half** (positions 4–6), **swap them**. If split (one in each half):  
- **K1 (R)**: Move the left card to position 1 and the right card to position 3.  
- **K2 (B)**: Swap the two cards.  
- **K3 (G)**: Move the right card to the end of the queue.  

**Supported Rules:**  
- **K1 (R)**: Swaps cards in the same half (BOTH_LEFT/BOTH_RIGHT) and moves split cards to the left half (positions 1 and 3).  
- **K2 (B)**: Swaps split cards.  
- **K3 (G)**: Moves the right card to the end when split.  

**Unresolved Cases:**  
- **K1 (R)**: No evidence for BOTH_RIGHT behavior (e.g., if both cards are in the right half).  
- **K3 (G)**: No evidence for BOTH_RIGHT behavior (e.g., if both cards are in the right half).  

**Evidence from Trajectory H11:**  
- **K1 (R)**: Split cards (positions 2 and 5) → moved to positions 1 and 3. Both in left half (positions 1 and 3) → swapped.  
- **K2 (B)**: Split cards (positions 3 and 6) → swapped.  
- **K3 (G)**: Split cards (positions 2 and 5) → right card moved to end.  

**Citations:**  
- Step 1 (K2): Split → swapped.  
- Step 2 (K1): Split → moved to left half.  
- Step 3 (K1): Both in left half → swapped.  
- Step 4 (K3): Split → right card moved to end.  
- Step 5 (K1): Both in left half → swapped.  

**Terminal Reward:** 0 (goal not reached within budget).
</trajectory_skill>

<trajectory_skill id="H14">


### Skill Output

**Provisional Skill:**  
When pressing a key (K1, K2, or K3) for a color, the effect depends on the positions of the two cards of that color:  
- **K2 (B)**: If the two B cards are split (one in each half), **swap their positions**.  
- **K1 (R)**: If the two R cards are split, **move both to the front of the queue**.  
- **K3 (G)**: If the two G cards are split, **move the second G card to the end of the queue**.  

**Observed Conditions:**  
- **K2 (B)**: Split cards (e.g., B38 at position 2 and B67 at position 5) are swapped in steps 2 and 4.  
- **K1 (R)**: Split cards (e.g., R91 at position 3 and R92 at position 4) are moved to the front in steps 3 and 5.  
- **K3 (G)**: Split cards (e.g., G67 at position 1 and G43 at position 4) have the second G card moved to the end in step 1.  

**Unverified Possibilities:**  
- **K1 (R)**: When both R cards are in the left half (BOTH_LEFT), the skill does not specify the effect.  
- **K3 (G)**: When both G cards are in the right half (BOTH_RIGHT), the skill does not specify the effect.  

**Resolved Cases:**  
- **K2 (B)**: Split cards are consistently swapped.  
- **K1 (R)**: Split cards are moved to the front.  
- **K3 (G)**: Split cards have the second card moved to the end.  

**Terminal Outcome:**  
The final queue after five steps matches the goal, but the reward is 0. This may indicate an inconsistency in the reward logic or an external factor not captured in the provided data.  

**Citations:**  
- **Trajectory ID H14, Step 1**: K3 (G) split → G43 moved to end.  
- **Trajectory ID H14, Step 2**: K2 (B) split → B cards swapped.  
- **Trajectory ID H14, Step 3**: K1 (R) split → R cards moved to front.  
- **Trajectory ID H14, Step 4**: K2 (B) split → B cards swapped.  
- **Trajectory ID H14, Step 5**: K1 (R) split → R cards moved to front.
</trajectory_skill>

<trajectory_skill id="H17">


**Skill Output:**  
The key presses for K1, K2, and K3 rearrange the two cards of their respective colors based on their positions:  
- **K1 (R):** When both R cards are *split* (one in first half, one in second), swap them.  
- **K2 (B):** When both B cards are in the *right half* (positions 4–6), move the first B card to the front and the second to the back. If they are already in front/back, pressing K2 swaps them.  
- **K3 (G):** When both G cards are *split*, swap them.  

**Supported Rules:**  
1. **Split (SPLIT):** Swap the two cards of the inspected color.  
2. **Right Half (BOTH_RIGHT):** Move the first card of the color to the front, the second to the back. If already in front/back, swap them.  

**Unresolved Cases:**  
- The exact rule for K2 when both B cards are in the right half (BOTH_RIGHT) is ambiguous. The action in step 2 (moving B79 to front) and step 3 (swapping B12 and B79) suggests a conditional rule that depends on their positions, which may not align with a single universal rule for "BOTH_RIGHT."  

**Evidence:**  
- Trajectory H17 confirms K1 and K3 swap split cards.  
- K2’s behavior in steps 2 and 3 indicates a mix of moving to front/back and swapping, depending on positions.  

**Untested Possibility:**  
The rule for K2 in BOTH_RIGHT might involve moving the two B cards to the front and back regardless of their initial positions, but this is not confirmed by the trajectory.  

**Resolved Cases:**  
- K1 and K3 consistently swap split cards.  
- K2’s action in step 2 (moving B79 to front) and step 3 (swapping B12 and B79) are consistent with the described rules.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill:**  
The key presses rearrange the queue based on the color and positions of the two cards of that color. For **K1 (R)**:  
- If both R cards are in the **same half** (BOTH_LEFT or BOTH_RIGHT), they are **swapped**.  
- If split (one in each half), the **second R (in the second half)** is moved to the end.  

For **K2 (B)**:  
- If both B cards are in the **same half** (BOTH_LEFT), the **second B (in the first half)** is moved to the end.  
- If split, **no action** is taken.  

For **K3 (G)**:  
- If both G cards are in the **same half** (BOTH_LEFT or BOTH_RIGHT), they are **swapped**.  
- If split, the **second G (in the second half)** is moved to the end.  

**Observed Rules:**  
- **K1 (R)** swaps R cards in same halves, moves second R in split.  
- **K2 (B)** moves second B to end in BOTH_LEFT, no action in split.  
- **K3 (G)** swaps G cards in same halves, moves second G in split.  

**Unresolved Cases:**  
- **K2 (B)** in **BOTH_RIGHT** (untested).  
- **K3 (G)** in **BOTH_RIGHT** (untested).  

**Terminal Reward (0):**  
The goal state was not reached within the budget, indicating the current rules do not guarantee success.  

**Evidence:**  
Trajectories H18 steps confirm the above rules for all tested cases. Split cases (e.g., K3 in H18 step 5) follow the "move second card to end" rule. Unresolved cases (e.g., K2 in BOTH_RIGHT) require further testing.
</trajectory_skill>