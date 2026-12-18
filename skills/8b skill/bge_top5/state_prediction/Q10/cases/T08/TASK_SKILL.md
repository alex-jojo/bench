<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q10

**Supported Rules:**
1. **K2 (B)**:
   - **Both_LEFT**: When both B cards are in positions 1–3, swap the rightmost B (position 3) with the card at position 5.  
     *Example*: Trajectory H04, Step 1: B76 (position 3) swapped with G44 (position 5).  
   - **Split**: When B cards are split (one in left, one in right), no change occurs.  
     *Example*: Trajectory H04, Step 5: B66 (position 2) and B76 (position 5) remain unchanged after pressing K2.

2. **K1 (G)**:
   - **Split**: When G cards are split (one in left, one in right), move the left G to position 1.  
     *Example*: Trajectory H04, Step 2: G44 (position 3) moved to position 1.  
   - **Unresolved**: In Trajectory H04, Step 4, pressing K1 on split G cards (positions 2 and 6) did not alter their positions. This may indicate an exception, alternative rules, or a case where the split condition is not fully met (e.g., G cards not in the same split category). Further testing is required.

3. **K3 (R)**:
   - **Split**: When R cards are split (one in left, one in right), swap the left R with the next position (position 4) and the right R with the next position (position 5).  
     *Example*: Trajectory H04, Step 3: R44 (position 3) moved to 4, R89 (position 4) moved to 5.  
   - **Unresolved**: Cases where both R cards are in the left or right halves are not observed in the trajectory. Rules for these scenarios remain untested.

**Observations:**
- The terminal reward (0) indicates the goal was not achieved within the budget, but intermediate steps (e.g., Step 3) show valid rearrangements.  
- **Untested Possibilities**:  
  - For K1, the rule may depend on additional conditions (e.g., card identities or other positions).  
  - For K2, the "Split" rule may have exceptions when the right B is in position 5.  
  - For K3, rules for both-left or both-right scenarios are unverified.  

**Caveats**:  
- A single example (e.g., Step 4) cannot establish a universal rule.  
- The skill assumes the rules apply consistently unless contradicted by further evidence.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Supported Rules**
1. **Key K2 (Color B):**
   - **BOTH_RIGHT (both B cards in positions 4–6):** Move the **leftmost B** to the **front**, shifting all preceding cards right.  
     *Example:* From `["G68","R81","G98","B6","B42","R3"]` (B at 4,5), pressing K2 results in `["B6","G68","R81","G98","B42","R3"]`.
   - **BOTH_LEFT (both B cards in positions 1–3):** Swap the **two B cards** and the **cards between them** (if any).  
     *Example:* From `["B42","B6","G68","R81","G98","R3"]` (B at 1,2), pressing K2 swaps positions 3 and 4: `["B42","B6","G98","R81","G68","R3"]`.

2. **Key K3 (Color R):**
   - **SPLIT (one R in each half):** Move the **leftmost R** to **position 4**, shifting cards after it right.  
     *Example:* From `["B6","G68","R81","G98","B42","R3"]` (R at 3,6), pressing K3 results in `["B6","G68","G98","R81","B42","R3"]` (R at 4,6).  
     *Note:* In the final step, pressing K3 again moves the **rightmost R** to **position 2**, but this is an **untested case** (see below).

3. **Key K1 (Color G):**  
   - **Unrecorded behavior.** No direct evidence from the trajectory, so its rules remain **unresolved**.

---

#### **Unresolved Cases**
- **K3 (R) when SPLIT:**  
  - The rule for moving the left R to position 4 fits step 2 but fails in step 4. In step 4, the left R (position 4) is moved to position 2 instead. This suggests a **split rule** may vary or involve additional logic (e.g., prioritizing the right R in certain contexts).  
  - **Example:** From `["B42","B6","G98","R81","G68","R3"]` (R at 4,6), pressing K3 results in `["B42","R3","G98","R81","G68","B6"]` (R at 2,4). This implies an **alternative rule** for SPLIT: move the **rightmost R** to position 2.  
  - **Conflict:** The same key and case (SPLIT) may have **inconsistent behavior** in different states, violating the assumption that "the same key and case always use the same rearrangement rule." This **untested possibility** requires further observation.

---

#### **Evidence from Trajectory H09**
- **Steps 1–4** demonstrate that pressing K2 and K3 alters the queue by moving specific cards based on their positions.  
- **Goal achieved** in 4 steps (budget 5), confirming the rules work for the recorded conditions.  
- **Untested scenarios** (e.g., K3's SPLIT behavior) highlight the need for additional data to resolve ambiguities.

---

#### **Conclusion**
The rules for K2 and K3 are **partially validated** by the trajectory, but **K3's SPLIT behavior** remains **uncertain**. Key K1's rules are **untested**. Always verify consistency across states and branch cases.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules
**K1 (G):**
- **BOTH_LEFT**: When both G cards are in positions 1-3, pressing K1 swaps the first two positions with the G cards, moving the left G to position 3 and the right G to position 4.  
  *Example*: Trajectory H12, step 4: [B46, G19, G26, ...] → [B98, B46, G19, G26, ...] (G19 and G26 move to positions 3 and 4).  
- **SPLIT**: When one G is in positions 1-3 and the other in 4-6, pressing K1 moves the left G to the front.  
  *Example*: Trajectory H12, step 5: [B98, B46, G19, G26, ...] → [G19, B46, B98, G26, ...] (G19 moves to front).

**K2 (B):**
- **BOTH_LEFT**: When both B cards are in positions 1-3, pressing K2 moves the rightmost B to position 5.  
  *Example*: Trajectory H12, step 6: [G19, B46, B98, ...] → [G19, B46, R25, G26, B98, ...] (B98 moves to position 5).  
- **BOTH_RIGHT**: When both B cards are in positions 4-6, pressing K2 moves the leftmost B to the front.  
  *Example*: Trajectory H12, step 1: [G26, R25, R37, B98, B46, G19] → [B98, G26, R25, R37, B46, G19] (B98 moves to front).

**K3 (R):**
- **BOTH_LEFT**: When both R cards are in positions 1-3, pressing K3 moves them to positions 4 and 5.  
  *Example*: Trajectory H12, step 2: [B98, G26, R25, R37, ...] → [B46, B98, G26, R25, R37, ...] (R25 and R37 move to positions 4 and 5).  
- **Unresolved Case**: When both R cards are in positions 4-6, the effect is unclear. Trajectory H12, step 3 shows no change to R positions, but this may be due to overlapping swaps with other cards (e.g., G cards).

### Unresolved Cases
- **K3 (R)**: When both R cards are in positions 4-6, the rearrangement rule is not fully determined from the provided trajectory. Further observations are needed to confirm the exact behavior.

### Applicability
These rules apply to the given instance and trajectory. The terminal reward of 1 confirms that the sequence of actions successfully reaches the goal state within the budget.
```
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Rearrangement Rules for Key Presses in Instance Q10

#### Supported Rules:
1. **K1 (Color G):**  
   - **Case: BOTH_RIGHT**  
     Swap the two G cards.  
     *Example:* In step 3, G74 (position 4) and G32 (position 6) swapped to positions 5 and 6.  
     *Example:* In step 5, G32 (position 4) and G74 (position 5) swapped to positions 6 and 4.  

2. **K2 (Color B):**  
   - **Case: SPLIT**  
     Move the left B card to the right half and the right B card to the left half.  
     *Example:* In step 4, B28 (position 2) and B9 (position 4) moved to positions 6 and 3.  

3. **K3 (Color R):**  
   - **Case: SPLIT**  
     Move the left R card to the right half and the right R card to the left half.  
     *Example:* In step 1, R18 (position 1) and R39 (position 4) moved to positions 2 and 5.  
     *Example:* In step 2, R18 (position 2) and R39 (position 5) moved to positions 3 and 1.  

#### Unresolved Cases:
- **K3 (Color R):**  
  - No observed behavior for **BOTH_LEFT** or **BOTH_RIGHT** cases.  
  - The rule for **SPLIT** may involve additional logic (e.g., swapping or positional shifts) not fully captured by the examples.  

#### Observations:
- The trajectory achieves the goal within the budget, confirming the rules' applicability.  
- Untested scenarios (e.g., K3 in **BOTH_LEFT**) require further validation.  

#### Notes:
- Rules are derived from the public trajectory (H14) and assume consistent behavior for the same key and case.  
- Ambiguity remains for K3 in non-SPLIT cases.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Rearrangement Rules for Keys K1, K2, K3  

#### **Supported Rules**  
1. **K1 (Color G):**  
   - **BOTH_LEFT**: Move both G cards to the right, maintaining their original order.  
     - Example: Step 6 (before: G96, G66 at positions 1–2 → after: G96, G66 at positions 2–3).  
   - **BOTH_RIGHT**: Move both G cards to the left, maintaining their original order.  
     - Example: Step 2 (before: G66, G96 at positions 5–6 → after: G66, G96 at positions 4–5).  
   - **SPLIT**: Move the left G card to the front, leaving the right G card in its position.  
     - Example: Step 4 (before: G66 at position 3, G96 at position 4 → after: G66 at position 1, G96 at position 4).  

2. **K2 (Color B):**  
   - **SPLIT**: Move the right B card to the left half (specifically, to position 4).  
     - Example: Step 1 (before: B68 at position 1, B74 at position 5 → after: B68 at position 1, B74 at position 4).  
   - **BOTH_RIGHT**: Unresolved. The trajectory does not provide sufficient evidence to confirm the rule.  

3. **K3 (Color R):**  
   - **BOTH_LEFT**: Move both R cards to the front, maintaining their original order.  
     - Example: Step 3 (before: R57, R79 at positions 2–3 → after: R57, R79 at positions 1–2).  

#### **Unresolved Cases**  
- **K2 (BOTH_RIGHT)**: The trajectory does not include a case where both B cards are in the right half (positions 4–6). The step where this might occur (Step 5) shows no clear pattern for rearrangement.  
- **K1 (SPLIT)**: While the rule for SPLIT is partially observed, further testing would confirm if the left G card is always moved to the front or if additional conditions apply.  

#### **Observations**  
- The terminal reward is **0**, indicating the goal state was not reached within the budget.  
- All steps in the trajectory are valid, but the rearrangement rules for K2 (BOTH_RIGHT) remain untested.  
- The rules are consistent with the observed transitions, but alternative explanations (e.g., swaps or partial shifts) cannot be ruled out without additional data.  

#### **Applicability**  
These rules apply to the instance **Q10** and are based on the trajectory **H15**. They are valid for the recorded conditions but may not generalize to all possible card configurations.
</trajectory_skill>