<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Keys K1, K2, K3

#### **Supported Rules**
1. **Key K1 (G)**  
   - **SPLIT**: When the two G cards are split (one in the left half [positions 1–3], one in the right half [positions 4–6]), the **left G card moves to position 1**, and the right G card remains in its original position.  
     *Example*: In step 4, G cards were at positions 3 and 6 (split). After pressing K1, G17 (left G) moved to position 1, and G36 (right G) stayed at position 6.

2. **Key K2 (R)**  
   - **BOTH_LEFT**: When both R cards are in the left half (positions 1–3), they **shift right by one position** (positions 2–4).  
     *Example*: In step 1, R cards were at positions 1 and 2 (BOTH_LEFT). After pressing K2, they moved to positions 2 and 3.  
   - **BOTH_RIGHT/SPLIT**: No change.  
     *Example*: In step 2 (R cards at positions 3 and 4, SPLIT) and step 5 (R cards at positions 4 and 5, BOTH_RIGHT), pressing K2 left the queue unchanged.

3. **Key K3 (B)**  
   - **BOTH_RIGHT**: When both B cards are in the right half (positions 4–6), they **shift left by one position** (positions 3–5).  
     *Example*: If B cards were at positions 5 and 6 (BOTH_RIGHT), pressing K3 would move them to positions 4 and 5.  
   - **BOTH_LEFT/SPLIT**: No change.  
     *Example*: In step 3 (B cards at positions 1 and 2, BOTH_LEFT) and step 7 (B cards at positions 2 and 6, SPLIT), pressing K3 left the queue unchanged.

#### **Unresolved Cases**
- **K1 (G)**: Behavior when both G cards are in the left or right half is untested (no observations in the trajectory).  
- **K2 (R)**: Behavior when both R cards are split (e.g., one in left, one in right) is untested.  
- **K3 (B)**: Behavior when both B cards are split is untested.  

#### **Evidence**
- **Trajectory H01** provides direct observations for the rules above.  
- The terminal reward of **0** indicates the goal was not reached, but the steps confirm the rules for the observed cases.  
- Unresolved cases cannot be inferred from the given data.  

This skill applies to the instance **Q03** and is derived from the public trajectory **H01**.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for K1, K2, K3 Based on Split Cases

**Rules for Split Cases (both cards of the color in different halves):**

- **K1 (Green):**  
  - **Action:** Move the left green card to the **left half's end** (position 3), and leave the right green card unchanged.  
  - **Example:** From positions 1 and 6 → positions 3 and 6.  

- **K2 (Red):**  
  - **Action:** Move the left red card to the **left half's start** (position 1), and leave the right red card unchanged.  
  - **Example:** From positions 3 and 6 → positions 1 and 6.  

- **K3 (Blue):**  
  - **Action:** Move the left blue card to the **left half's start** (position 1), and move the right blue card to the **right half's start** (position 4).  
  - **Example:** From positions 3 and 6 → positions 2 and 5 (first step), or from positions 2 and 5 → positions 1 and 4 (third step).  

**Applicability:**  
These rules apply **only to split cases** (one card in each half). The trajectory does not provide evidence for rules when both cards are in the same half (BOTH_LEFT or BOTH_RIGHT).  

**Unresolved Cases:**  
- Rules for **BOTH_LEFT** or **BOTH_RIGHT** scenarios are not tested in this instance.  
- The terminal reward (reward: 1) confirms the sequence of actions achieved the goal, but does not validate the rules for unobserved cases.  

**Evidence:**  
- Trajectory H04 (steps 1–4) demonstrates consistent behavior for split cases across all three keys.  
- No contradictions in the observed transitions.  

**Note:** This skill is specific to the split cases observed in the given trajectory and does not generalize to untested scenarios.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Rearrangement Rules for Key Presses in Instance Q03

#### Supported Rules
1. **Key K1 (G)**:
   - **Split (one card in left, one in right)**: Move the left G card **right by one position**.
   - **Both in left (positions 1-3)**: Move the left G card **right by one position**.
   - **Both in right (positions 4-6)**: Move the left G card **left by one position**.

2. **Key K2 (R)**:
   - **Split**: Move the left R card **right by one position**.
   - **Both in left**: Move the **right R card** **right by one position**.
   - **Both in right**: Move the left R card **left by one position**.

3. **Key K3 (B)**:
   - **Split**: Move the left B card **to the end of the queue**.
   - **Both in right**: Move the left B card **left by one position**.
   - **Both in left**: Move the left B card **to the end of the queue** (untested; inferred from K1/K2 patterns).

#### Applicability
- **Trajectory H06** confirms the rules for split cases (K1, K2, K3) and both-in-right (K2, K3). For K1, both-in-left is supported by steps 3 and 5. For K2, both-in-left is supported by step 6. K3's both-in-left rule remains untested but is inferred to align with K1/K2's behavior.

#### Unresolved Cases
- **Key K3's both-in-left scenario**: No explicit example in the trajectory. The rule is inferred but not validated.
- **Key K1's both-in-right scenario**: Not observed in the trajectory, so the rule is speculative.

#### Evidence
- **Step 1 (K3)**: Split B cards (1 and 5) → move left B (1) to end (6).
- **Step 2 (K2)**: Split R cards (1 and 5) → move left R (1) to 2.
- **Step 3 (K1)**: Split G cards (1 and 3) → move left G (1) to 2.
- **Step 4 (K3)**: Both B in right (5 and 6) → move left B (5) to 4.
- **Step 5 (K1)**: Split G cards (2 and 4) → move left G (2) to 3.
- **Step 6 (K2)**: Both R in left (2 and 3) → move right R (3) to 4.

#### Notes
- The rules are derived from observed transitions and assume consistent behavior across all cases. Unresolved cases require further testing.
</trajectory_skill>

<trajectory_skill id="H07">


```markdown
## Skill: Rearrangement Rules for Keys K1, K2, K3

### Supported Rules

**K1 (G):**
- **BOTH_LEFT**: Move the two G cards to positions 3 and 4 (left half).  
  *Example:* Trajectory H07, Step 4: G cards in positions 2 and 3 (left) → moved to 3 and 4.
- **BOTH_RIGHT**: Move the two G cards to positions 3 and 4 (left half).  
  *Example:* Trajectory H07, Step 1: G cards in positions 4 and 5 (right) → moved to 3 and 4.
- **SPLIT**: Move the left G card to position 1, leaving the right G card in its original position.  
  *Example:* Trajectory H07, Step 5: G cards in positions 3 and 4 (split) → left G (position 3) moved to 1.

**K2 (R):**
- **BOTH_RIGHT**: Move the rightmost R card to position 2 (left half).  
  *Example:* Trajectory H07, Step 2: R cards in positions 5 and 6 (right) → right R (position 6) moved to 2.
- **SPLIT**: Move the left R card to position 3 (left half).  
  *Example:* Trajectory H07, Step 6: R cards in positions 2 and 5 (split) → left R (position 2) moved to 3.
- **BOTH_LEFT** (untested): Likely move the left R card to position 5 (right half).  
  *Note:* No explicit test case exists for this scenario.

**K3 (B):**
- **SPLIT**: Swap the two B cards.  
  *Example:* Trajectory H07, Step 3: B cards in positions 1 and 6 (split) → swapped to positions 5 and 6.
- **BOTH_LEFT/BOTH_RIGHT** (untested): Likely swap cards to opposite halves.  
  *Note:* No explicit test case exists for this scenario.

### Unresolved Cases
- **K2 BOTH_LEFT**: Rule not tested; speculative behavior may involve moving the left R to the right half.
- **K1 SPLIT**: Only tested case involves left G moving to position 1; no evidence for other split configurations.
- **K3 BOTH_LEFT/BOTH_RIGHT**: No data to confirm rules for same-half scenarios.

### Observations
- All tested cases align with the described rules, achieving the goal in 6 steps (reward 1).  
- Key actions consistently manipulate card positions based on color and split/alignment states.  
- Untested cases require further validation but follow logical patterns inferred from existing data.
```
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q03

## Supported Rules
1. **K1 (G)**:
   - **BOTH_LEFT**: Moves both G cards to the right half (positions 4-6), shifting them right by one position.  
     *Example*: Initial G cards at positions 2 and 3 → after K1 press, they are at positions 3 and 4 (split).
   - **SPLIT**: Swaps the left and right G cards.  
     *Example*: If G cards are in split positions, they are swapped to the opposite half.

2. **K2 (R)**:
   - **SPLIT**: Moves the right R card to the left half (positions 1-3), while the left R card remains.  
     *Example*: R cards at positions 2 (left) and 5 (right) → after K2 press, R cards are at positions 2 and 3 (split).
   - **BOTH_LEFT**: Moves both R cards to the right half (positions 4-6), shifting them right by one position.  
     *Example*: R cards at positions 2 and 3 (left) → after K2 press, they are at positions 3 and 4 (split).

3. **K3 (B)**:
   - **SPLIT**: Swaps the left and right B cards, moving the left B to the right half and the right B to the left half.  
     *Example*: B cards at positions 1 (left) and 6 (right) → after K3 press, B cards are at positions 5 (left) and 6 (right).
   - **BOTH_RIGHT**: No change (untested).  
     *Example*: B cards at positions 5 and 6 (right) → after K3 press, they remain in positions 5 and 6 (untested).

## Unresolved Cases
- **K3 (B) BOTH_RIGHT**: The rule for both B cards in the right half is unclear. Step 3 shows no change, but step 6 suggests a potential split. Further evidence is needed.
- **K1 (G) BOTH_RIGHT**: No observed case, so rules for this scenario remain untested.
- **K2 (R) BOTH_RIGHT**: No observed case, so rules for this scenario remain untested.

## Observations
- The trajectory shows that K1, K2, and K3 have distinct rearrangement patterns based on the position of their respective colors.
- The goal state was achieved in step 5 (after K2 press), but the reward was 0 due to budget exhaustion.
- All rules are inferred from observed transitions and must be validated with additional data.
```
</trajectory_skill>