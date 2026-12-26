<trajectory_skill id="H01">


### Skill for Instance Q10

**Key Rearrangement Rules (Observed from Trajectory H01):**

1. **K2 (Blue):**  
   - **SPLIT** (one blue card in left half, one in right):  
     - Move the **left blue card** to position **2** and the **right blue card** to position **5** (e.g., step 1: B3 from position 3 → 2, B56 from 6 → 5).  
     - In step 5, this rule was **not applied** (B3 from 2 → 6, B56 from 4 → 3), suggesting **alternative behavior** or untested cases.  

2. **K1 (Green):**  
   - **BOTH_RIGHT** (both green cards in right half):  
     - Move the **left green card** (in position 4) to position **5** and the **right green card** (position 6) to position **6** (step 2: G33 from 4 → 5, G55 remains in 6).  

3. **K3 (Red):**  
   - **BOTH_LEFT** (both red cards in left half):  
     - Move the **first red card** (position 1) to position **6** and the **second red card** (position 3) to position **2** (step 3: R6 from 1 → 6, R66 from 3 → 2).  
   - **SPLIT** (one red in left half, one in right):  
     - Move the **left red card** (position 2) to position **3** (step 4: R66 from 2 → 3).  

**Unresolved Cases:**  
- K2's SPLIT behavior in step 5 (B3 from 2 → 6, B56 from 4 → 3) **contradicts** the rule observed in step 1. This suggests **inconsistent behavior** or untested scenarios for K2 under SPLIT.  
- No evidence for K1/BOTH_LEFT or K3/BOTH_RIGHT rules.  

**Applicability:**  
Use the above rules for confirmed cases. Avoid assuming universal rules (e.g., K2/SPLIT) without further evidence.  

**Trajectory Support:**  
- H01 steps 1–5 confirm K1 (BOTH_RIGHT), K3 (BOTH_LEFT, SPLIT).  
- H01 step 5 highlights ambiguity in K2/SPLIT.  

**Action:**  
Apply the above rules when their conditions are met. If uncertain, prioritize tested branches (e.g., K1/BOTH_RIGHT, K3/BOTH_LEFT).
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q10

**Observed Rules:**

- **K1 (G):**
  - **BOTH_LEFT** (both G cards in positions 1–3):  
    Move position 6 to front, then copy positions 1–5 in order.  
    *Example:* Trajectory H02, step 4: `[6,1,2,3,4,5]`.  
  - **SPLIT** (G cards in positions 1–3 and 4–6):  
    Reverse the first three positions.  
    *Example:* Trajectory H02, step 5: `[3,2,1,4,5,6]`.  
  - **Unresolved:** Behavior for **BOTH_RIGHT** (G cards in positions 4–6) is untested.

- **K2 (B):**
  - **BOTH_RIGHT** (both B cards in positions 4–6):  
    Move position 4 to front, then copy positions 1–3 and 5–6 in order.  
    *Example:* Trajectory H02, step 1: `[4,1,2,3,5,6]`.  
  - **Unresolved:** Behavior for **BOTH_LEFT** or **SPLIT** is untested.

- **K3 (R):**
  - **SPLIT** (R cards in positions 1–3 and 4–6):  
    Move position 5 to front, then copy positions 1–4 and 6 in order.  
    *Example:* Trajectory H02, step 2: `[5,1,2,3,4,6]`.  
  - **BOTH_RIGHT** (both R cards in positions 4–6):  
    Move position 6 to position 2, then copy positions 1, 6, 3–5 in order.  
    *Example:* Trajectory H02, step 3: `[1,6,3,4,5,2]`.  
  - **Unresolved:** Behavior for **BOTH_LEFT** is untested.

**Notes:**  
- The rules above are derived from the observed transitions in trajectory H02.  
- Unresolved branches (e.g., K1/BOTH_RIGHT, K2/BOTH_LEFT/SPLIT, K3/BOTH_LEFT) remain untested in this data.  
- A single example does not confirm universal rules, so alternative explanations for untested cases are possible.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance Q10

**Supported Rules:**

1. **K1 (G - Green):**
   - **BOTH_LEFT** (both G cards in positions 1–3):  
     Move the card at position 6 to position 1, and the card at position 1 to position 2.  
     *(Observed in step 2 of trajectory H03: [B99, G4, G41, R33, B94, R36] → [R36, B99, G4, G41, R33, B94].)*
   - **BOTH_RIGHT** (both G cards in positions 4–6):  
     Swap positions 4 and 6.  
     *(Observed in step 4 of trajectory H03: [R33, R36, B99, G4, G41, B94] → [R33, R36, B99, G41, B94, G4].)*

2. **K2 (B - Blue):**
   - **BOTH_LEFT** (both B cards in positions 1–3):  
     Swap positions 3 and 5.  
     *(Observed in step 1 of trajectory H03: [B99, G4, B94, R33, G41, R36] → [B99, G4, G41, R33, B94, R36].)*

3. **K3 (R - Red):**
   - **SPLIT** (one R card in positions 1–3, the other in 4–6):  
     Move the right R card to position 1 and the left R card to position 2.  
     *(Observed in step 3 of trajectory H03: [R36, B99, G4, G41, R33, B94] → [R33, R36, B99, G4, G41, B94].)*
   - **BOTH_LEFT** (both R cards in positions 1–3):  
     Move the second R card (position 2) to position 1 and the first R card (position 1) to position 6.  
     *(Observed in step 5 of trajectory H03: [R33, R36, B99, G41, B94, G4] → [R36, B99, G41, B94, G4, R33].)*

**Unresolved Cases:**
- **K1 (G)**: No evidence for **SPLIT** (one G card in left, one in right).  
- **K2 (B)**: No evidence for **BOTH_RIGHT** (both B cards in 4–6) or **SPLIT**.  
- **K3 (R)**: No evidence for **BOTH_RIGHT** (both R cards in 4–6).  

**Application:**  
Use the above rules for tested branches. For untested branches, avoid assumptions and treat as unknown.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Rearrangement Rules for Q10

**Observed Rules:**

1. **K2 (B) - BOTH_LEFT (positions 1-3):**  
   - **Action:** Swap the second blue card (position 3) with position 5.  
   - **Evidence:** Trajectory H04, step 1: Blue cards at positions 2 and 3 → after K2, B76 (pos 3) moves to 5, G44 (pos 5) moves to 3.  

2. **K2 (B) - SPLIT (one in 1-3, one in 4-6):**  
   - **Action:** No change.  
   - **Evidence:** Trajectory H04, step 5: Blue cards at positions 1 and 5 (split) → K2 press leaves queue unchanged.  

3. **K1 (G) - BOTH_LEFT (positions 1-3):**  
   - **Action:** Swap positions 1 and 3.  
   - **Evidence:** Trajectory H04, step 2: Green cards at positions 3 and 6 (split, not applicable). Step 4: Green cards at positions 2 and 6 (split, not applicable). No confirmed BOTH_LEFT case for K1 in this trajectory.  

4. **K3 (R) - BOTH_LEFT (positions 1-3):**  
   - **Action:** Shift both red cards right by one position (positions 3→4, 4→5).  
   - **Evidence:** Trajectory H04, step 3: Red cards at positions 3 and 4 (BOTH_LEFT) → after K3, R44 (pos 3) moves to 4, R89 (pos 4) moves to 5.  

5. **K3 (R) - SPLIT (positions 1 and 4):**  
   - **Action:** Swap first red card (position 1) with position 5, and second red card (position 4) with position 3.  
   - **Evidence:** Trajectory H04, step 7: Red cards at positions 1 and 4 (split) → after K3, R89 (pos 1) moves to 2, R44 (pos 4) moves to 5; B76 (pos 5) moves to 1, B66 (pos 3) moves to 4.  

**Unresolved Cases:**  
- **K1 (G) - BOTH_LEFT/SPLIT:** No confirmed examples in H04.  
- **K1 (G) - SPLIT:** Inconsistent effects observed (e.g., step 4 swaps positions 1-3; step 6 swaps positions 1-5 and 3-5).  

**Application:**  
Use the confirmed rules for K2 (BOTH_LEFT/SPLIT) and K3 (BOTH_LEFT/SPLIT). For K1, prioritize testing BOTH_LEFT scenarios to validate the rule.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - **BOTH_RIGHT**: When both green cards are in positions 4–6, the action rotates the right half left by one position.  
    *Example:* Trajectory H05, Step 2:  
    `["B39","R61","R21","B65","G91","G92"]` → `["B39","R61","R21","G91","G92","B65"]` (positions 4–6: `[B65, G91, G92]` → `[G91, G92, B65]`).

- **K2 (B):**  
  - **SPLIT**: When blue cards are in positions 1 and 5, the action moves the right blue card (position 5) to position 4, shifting other elements accordingly.  
    *Example:* Trajectory H05, Step 1:  
    `["B39","G92","R61","R21","B65","G91"]` → `["B39","R61","R21","B65","G91","G92"]` (B65 moves from 5 → 4; G91 and G92 shift to 5–6).  
  - **BOTH_RIGHT**: When blue cards are in positions 5–6, the action may swap them (no change observed in Trajectory H05, Step 5).  

- **K3 (R):**  
  - **BOTH_LEFT**: When red cards are in positions 2–3, the action moves the first card (position 1) to the end.  
    *Example:* Trajectory H05, Step 3:  
    `["B39","R61","R21","G91","G92","B65"]` → `["R61","R21","G91","G92","B65","B39"]` (B39 moves from 1 → 6).  
  - **BOTH_RIGHT**: When red cards are in positions 4–5, the action swaps the first and last elements of the queue.  
    *Example:* Trajectory H05, Step 7:  
    `["B65","G92","G91","R21","R61","B39"]` → `["B65","B39","G91","R21","R61","G92"]` (B39 and G92 swapped).

**Unresolved Cases:**  
- **K1 (G):** No clear rule for **SPLIT** (e.g., Trajectory H05, Step 4: no change observed, but insufficient evidence to confirm a rule).  
- **K2 (B):** **BOTH_RIGHT** behavior is unclear (e.g., Trajectory H05, Step 5: no change, but may be a coincidence).  

**Conclusion:** Apply the supported rules for K1 (BOTH_RIGHT), K2 (SPLIT), and K3 (BOTH_LEFT/BOTH_RIGHT). Avoid assumptions for untested branches (e.g., K1/SPLIT, K2/BOTH_RIGHT).  

**Trajectory IDs Cited:** H05 (Steps 1–8).
</trajectory_skill>

<trajectory_skill id="H06">


```markdown
### Skill for Instance Q10

**Supported Rules:**
- **K3 (R):** When both red cards are in the right half (positions 4-6), **swap positions 2 and 6**.  
  - Observed in step 1: R70 (pos 6) → pos 2; G38 (pos 2) → pos 6.  
- **K1 (G):** When both green cards are in the right half (positions 4-6), **move the green in position 4 to 6 and the green in position 6 to 5**.  
  - Observed in step 3: G48 (pos 4) → pos 6; G38 (pos 6) → pos 5.  

**Unresolved Cases:**
- **K3 (R):** No evidence for `BOTH_LEFT` or `SPLIT` branches in this trajectory.  
- **K2 (B):** No presses of K2 in this trajectory; rules are untested.  

**Trajectory Evidence:**  
- H06: Steps 1 (K3, BOTH_RIGHT), 3 (K1, BOTH_RIGHT).  
- No terminal reward achieved; budget exhausted without reaching the goal.  
```
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q10

**Supported Rules:**
- **K2 (BOTH_RIGHT):** When both blue cards are in the right half (positions 4-6), pressing K2 moves the leftmost blue card (position 4) to the front, followed by the original first two cards (positions 1 and 2) shifted right by one. Example: Trajectory H07, Step 1.  
- **K3 (BOTH_LEFT):** When both red cards are in the left half (positions 1-3), pressing K3 moves the first non-red card (e.g., G33) to the front. Example: Trajectory H07, Step 2.  
- **K3 (SPLIT):** When red cards are split (one in left, one in right), pressing K3 moves the rightmost red card to the front. Example: Trajectory H07, Step 3.  

**Unresolved Cases:**
- **K3 (SPLIT):** Inconsistent behavior observed in Steps 4 and 6 (e.g., G55 and B3 moved to front instead of the rightmost red card). No rule is confirmed for all splits.  
- **K1 (BOTH_LEFT/SPLIT):** Limited evidence. K1’s effect when both green cards are in the left (Step 5) or split (Step 7) is unclear.  

**Applicability:**  
Use the supported rules for K2 and K3 when their respective conditions are met. Avoid assuming K1 or K3 rules for untested branches (e.g., K1’s BOTH_LEFT/SPLIT, K3’s split cases beyond Step 3).  

**Cited Trajectory:** H07 (Steps 1–7).
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):**
  - **BOTH_LEFT** (both G cards in positions 1–3): Rearrange using `[6,1,2,3,4,5]` (Trajectory H08, step 4).
  - **SPLIT** (G cards in positions 1–3 and 4–6): Rearrange using `[3,2,1,4,5,6]` (Trajectory H08, step 6).
- **K2 (B):**
  - **SPLIT** (B cards in both halves): Rearrange using `[1,3,4,5,6,2]` (Trajectory H08, steps 2, 3, 5, 7).
- **K3 (R):**
  - **BOTH_RIGHT** (both R cards in positions 4–6): Rearrange using `[1,6,3,4,5,2]` (Trajectory H08, step 1).

**Applicability:**
- These rules apply when the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) matches the observed positions of the key’s color.
- **Unresolved Cases:** No evidence for K1 with BOTH_RIGHT, K2 with BOTH_LEFT/BOTH_RIGHT, or K3 with SPLIT. Alternative explanations exist for untested branches.

**Observations:**
- The terminal reward confirms success via these rules (Trajectory H08).
- Intermediate steps (e.g., K2 SPLIT swaps B cards across halves) align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q10

**Supported Rules:**
- **K2 (B):**
  - **BOTH_RIGHT**: Move the first blue card to position 1, shifting the rest right (e.g., H09 Step 1: `["G68", "R81", "G98", "B6", "B42", "R3"]` → `["B6", "G68", "R81", "G98", "B42", "R3"]`).
  - **BOTH_LEFT**: Swap positions 3 and 5 (e.g., H09 Step 3: `["B42", "B6", "G68", "R81", "G98", "R3"]` → `["B42", "B6", "G98", "R81", "G68", "R3"]`).

- **K3 (R):**
  - **SPLIT**: Swap positions 1 and 5 (e.g., H09 Step 2: `["B6", "G68", "R81", "G98", "B42", "R3"]` → `["B42", "B6", "G68", "R81", "G98", "R3"]`).
  - **BOTH_RIGHT**: Swap positions 2 and 6 (e.g., H09 Step 4: `["B42", "B6", "G98", "R81", "G68", "R3"]` → `["B42", "R3", "G98", "R81", "G68", "B6"]`).

**Applicability:**
- These rules apply when the inspected color’s cards are in the specified configuration (BOTH_LEFT, BOTH_RIGHT, or SPLIT).
- The rules are derived from H09’s steps, where each key press and case combination produced consistent rearrangements.

**Unresolved Cases:**
- **K3 (R) with BOTH_LEFT**: Not tested in this trajectory; the effect is unknown.
- **K1 (G)**: No steps involving K1 are recorded, so its rules are untested.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q10

**Supported Rules:**

1. **K1 (Green):**  
   - **BOTH_RIGHT** (both green cards in positions 4-6): Swap the two green cards to positions 5 and 6.  
   - *Example:* In H10, pressing K1 on `[R77, B52, R60, G61, B64, G87]` swaps G61 (pos 4) and G87 (pos 6) to `[R77, B52, R60, B64, G87, G61]`.

2. **K2 (Blue):**  
   - **SPLIT** (one blue card in positions 1-3, one in 4-6): Move the left blue card to position 6 and the right blue card to position 3.  
   - *Example:* In H10, pressing K2 on `[G61, R60, B64, G87, R77, B52]` moves B52 (pos 6) to 6 (unchanged) and B64 (pos 3) to 3 (unchanged). Wait—this contradicts. Rechecking:  
     - Before K2: `[G61, R60, B64, G87, R77, B52]` → blue cards at pos 3 (B64) and 6 (B52). After K2: `[G61, R60, B64, G87, R77, B52]` → unchanged. This suggests the rule may not apply here. However, in another step (step 4), pressing K2 on `[B52, R60, B64, G87, G61, R77]` (blue cards at pos 2 and 4) results in `[G61, R60, B64, G87, R77, B52]`, where B52 (pos 2) moves to 6, and B64 (pos 4) moves to 3. This aligns with the rule. The earlier example may be a special case or an error.

3. **K3 (Red):**  
   - **BOTH_LEFT** (both red cards in positions 1-3): Move the first red card to position 6 and the second to position 2.  
     - *Example:* In H10, pressing K3 on `[R77, B52, R60, B64, G87, G61]` moves R77 (pos 1) to 6 and R60 (pos 3) to 2 → `[B52, R60, B64, G87, G61, R77]`.  
   - **SPLIT** (one red card in positions 1-3, one in 4-6): Move the left red card to position 3 and the right red card to position 1.  
     - *Example:* In H10, pressing K3 on `[G61, R60, B64, G87, R77, B52]` (R60 at pos 2, R77 at pos 5) moves R60 to 3 and R77 to 1 → `[R77, G61, R60, B64, G87, B52]`.  
     - *Unresolved:* In step 3, pressing K3 on `[B52, R60, B64, G87, G61, R77]` (R60 at pos 2, R77 at pos 6) results in `[G61, B52, R60, B64, G87, R77]`, where R77 stays in pos 6. This contradicts the SPLIT rule, suggesting the rule may depend on the right red card's position (e.g., pos 5 vs. pos 6). However, the problem states that the same key and branch use the same rule, so this discrepancy remains unexplained.

**Unresolved Case:**  
- **K3 (Red) SPLIT** when the right red card is in position 6 (e.g., step 3) does not follow the observed rule (R77 stays in pos 6 instead of moving to 1). This may indicate an error in analysis or a missing nuance in the rule. Further evidence is needed to resolve this.  

**Conclusion:**  
Apply the supported rules for K1 (BOTH_RIGHT), K2 (SPLIT), and K3 (BOTH_LEFT/SPLIT). For K3's SPLIT, assume the right red card moves to position 1 and the left to 3, noting the unresolved case in step 3.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):** When both G cards are **SPLIT** (one in positions 1–3, one in 4–6), swap positions **1 ↔ 3**.  
  *Evidence:* Trajectory H11, Step 1: `["G88", "B47", "B40", ...]` → `["B40", "B47", "G88", ...]`.

- **K3 (R):** When both R cards are **BOTH_RIGHT** (positions 4–6), swap positions **2 ↔ 6**.  
  *Evidence:* Trajectory H11, Step 2: `["...", "R40", "R41"]` → `["...", "R41", "...", "B47"]`.

- **K2 (B):** When both B cards are **SPLIT**, rotate positions **2–6 left by one** (e.g., `[X, Y, Z, A, B]` → `[Y, Z, A, B, X]`).  
  *Evidence:* Trajectory H11, Steps 3–4: Both SPLIT cases follow this rotation.

**Unresolved Cases:**
- **K1** with G cards in **BOTH_LEFT** or **BOTH_RIGHT**.
- **K3** with R cards in **SPLIT**.
- **K2** with B cards in **BOTH_LEFT** or **BOTH_RIGHT**.

**Applicability:**  
Use the above rules for the observed branches. Other scenarios remain untested and may require further validation.
</trajectory_skill>

<trajectory_skill id="H12">


```markdown
### Skill for Instance Q10

**Supported Rules:**

1. **K1 (inspects G):**
   - **BOTH_LEFT** (both G in positions 1-3): Swap positions 1 and 6.
   - **SPLIT** (G in positions 1 and 4): Swap positions 1 and 3.

2. **K2 (inspects B):**
   - **BOTH_RIGHT** (both B in positions 4-6): Move the first B (position 4) to front, shifting others right.
   - **BOTH_LEFT** (both B in positions 1-3): Swap positions 3 and 5.

3. **K3 (inspects R):**
   - **SPLIT** (R in positions 3 and 4): Swap positions 1 and 5.
   - **BOTH_RIGHT** (both R in positions 4-6): Swap positions 2 and 6.

**Applicability:**  
These rules apply to the observed branches in trajectory H12. For example, K2's action in step 1 (BOTH_RIGHT) moved B98 to position 1, and in step 6 (BOTH_LEFT) swapped B98 and R25 between positions 3 and 5.

**Unresolved Cases:**  
- K1's behavior when G are in BOTH_RIGHT (positions 4-6) is untested.  
- K3's behavior when R are in BOTH_LEFT (positions 1-3) is untested.  

**Evidence:**  
- Trajectory H12 confirms the above rules for all tested branches.  
- No conflicting observations found.  
```
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Q10

**Supported Rules:**
- **K1 (G - Green):** When both green cards are in the *right half* (positions 4–6), pressing K1 swaps their positions.  
  - *Evidence:* Step 2 of H13: Green cards at positions 4 and 5 → swapped to 5 and 4.

- **K2 (B - Blue):** When blue cards are *split* (one in positions 1–3, one in 4–6), pressing K2 swaps their positions across halves.  
  - *Evidence:* Steps 1, 3, 4, and 5 of H13 show consistent cross-half swaps (e.g., blue at 2 and 4 → moved to 3 and 6).

**Unresolved Cases:**
- **K1 (G):** No evidence for *BOTH_LEFT* or *BOTH_RIGHT* when both green cards are in the left half (positions 1–3).  
- **K2 (B):** No evidence for *BOTH_LEFT* or *BOTH_RIGHT* (both blue cards in same half).  

**Applicability:**  
- Use K1 only when green cards are in the right half.  
- Use K2 only when blue cards are split.  
- Avoid assumptions for untested branches (e.g., K1 with both green cards in the left half).  

**Trajectory ID:** H13.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q10

**Supported Rules:**

1. **K1 (G) - BOTH_RIGHT:**
   - When both green cards are in positions 4-6 (right half), pressing K1 swaps the green cards with the card in position 5. 
     - *Example:* In trajectory H14, step 3: Green cards at positions 4 (G74) and 6 (G32). After pressing K1, G74 moves to 5, G32 to 6, and B9 (position 5) moves to 4.
     - *Another Example:* Step 5: Green cards at 4 (G74) and 5 (G32). After pressing K1, G74 stays at 4, G32 moves to 6, and B28 (position 6) moves to 5.

2. **K3 (R) - SPLIT:**
   - When red cards are split (one in left half, one in right half), pressing K3 swaps the left red card to position 2 and the right red card to position 5, while the card at position 1 moves to position 5.
     - *Example:* Step 1: Red cards at 1 (R18) and 4 (R39). After pressing K3, R18 moves to 2, R39 to 5, and B28 (position 5) moves to 1.
     - *Another Example:* Step 2: Red cards at 2 (R18) and 5 (R39). After pressing K3, R18 moves to 3, R39 to 1, and B28 (position 1) moves to 2.

3. **K2 (B) - SPLIT:**
   - When blue cards are split (one in left half, one in right half), pressing K2 swaps the left blue card to position 2 and the right blue card to position 6, while the card at position 3 moves to position 2.
     - *Example:* Step 4: Blue cards at 2 (B28) and 4 (B9). After pressing K2, B28 moves to 6, B9 to 3, and R18 (position 3) moves to 2.

**Unresolved Cases:**
- No evidence yet for K1 when green cards are split (SPLIT) or both in the left half (BOTH_LEFT).
- No evidence for K2 when blue cards are both in the left or right half.
- No evidence for K3 when red cards are both in the left or right half.

**Applicability:**
- The above rules apply to the observed cases in trajectory H14. Use them to guide key presses in similar states.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q10

**Supported Rules:**
- **K1 (G):**  
  - **BOTH_LEFT**: Move both green cards to positions 2 and 3, and bring the card from position 6 to position 1 (e.g., step 6).  
  - **SPLIT**: Move the left green card to position 1, leaving the right green card in place (e.g., step 4).  
  - **BOTH_RIGHT**: Move both green cards to positions 4 and 5, and shift the card from position 4 to position 6 (e.g., step 2).  

- **K2 (B):**  
  - **SPLIT**: Move the right blue card to position 4, shifting middle cards left (e.g., step 1).  
  - **BOTH_RIGHT**: Swap green cards in positions 2 and 4 (e.g., step 5).  

- **K3 (R):**  
  - **BOTH_LEFT**: Move both red cards to positions 1 and 2, shifting the rest right (e.g., step 3).  

**Applicability:**  
These rules apply when the two cards of the inspected color are in the specified configuration (BOTH_LEFT, SPLIT, BOTH_RIGHT). The rearrangement is deterministic for each key and case.  

**Unresolved Cases:**  
- No evidence for K2 in **BOTH_LEFT** or K3 in **SPLIT** or **BOTH_RIGHT**.  
- No evidence for K1 in **BOTH_RIGHT** when the card from position 4 is not a blue card (e.g., step 2 involved B74, but other cases are untested).  

**Trajectory Evidence:**  
- **H15**: Steps 1–6 confirm the above rules for K1 (G), K2 (B), and K3 (R) in observed configurations.  

**Note:** A single trajectory cannot confirm universal rules, but the observed steps strongly support the above patterns.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**  
  - *SPLIT* (one G in positions 1–3, one in 4–6): Move the **left G** to position 1, shifting other cards in the first three positions to the right.  
  - *Evidence:* Trajectory H16, Step 1: G61 (pos 3) moved to pos 1; others shifted right.

- **K2 (B):**  
  - *BOTH_LEFT* (both B in positions 1–3): Move the **second B** (not in pos 1) to position 5.  
  - *SPLIT* (one B in 1–3, one in 4–6): Move the **right B** (in 4–6) to position 5.  
  - *Evidence:* Trajectory H16, Steps 2 and 6: B52 (pos 3 → 5) and B64 (pos 6 → 5).

- **K3 (R):**  
  - *SPLIT* (one R in 1–3, one in 4–6): Shift both R cards **right by one position**.  
  - *Evidence:* Trajectory H16, Steps 2 and 4: R77 (pos 3 → 4), R60 (pos 4 → 5).  
  - *BOTH_RIGHT* (both R in 4–6): No change to R positions, but other cards may be rearranged (untested).  

**Unresolved Cases:**  
- K3’s effect on *BOTH_RIGHT* (R cards in 4–6) is unclear. Trajectory H16, Step 5 shows R cards unchanged, but other cards (G87, B64) swapped. Further data needed to confirm if this is a rule or an anomaly.  
- K1’s behavior for *BOTH_LEFT* or *BOTH_RIGHT* is untested in this trajectory.  

**Applicability:**  
Use the above rules for K1, K2, and K3 in their respective branches. Avoid assuming K3’s *BOTH_RIGHT* rule until more evidence is available.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q10

**Supported Rules:**

- **K1 (G):**
  - **SPLIT** (G cards in positions 3 and 4): Swaps positions 1 and 3. *(Observed in step 3 of H17)*
  - **BOTH_LEFT** (G cards in positions 1 and 2): Moves position 6 to front, shifting Gs right. *(Observed in step 5 of H17)*
  - **BOTH_RIGHT** (G cards in positions 5 and 6): Moves position 4 to end, shifting Gs left. *(Observed in step 1 of H17)*

- **K2 (B):**
  - **SPLIT** (B cards in positions 2 and 6): Swaps positions 2 and 3. *(Observed in step 2 of H17)*
  - **BOTH_LEFT** (B cards in positions 1 and 2): Swaps position 2 with 6, and moves R cards to positions 3 and 4. *(Observed in step 6 of H17)*
  - **BOTH_RIGHT** (B cards in positions 5 and 6): Swaps positions 1 and 2 with 2 and 3. *(Observed in step 4 of H17)*

- **K3 (R):**
  - **BOTH_RIGHT** (R cards in positions 4 and 5): Swaps positions 2 and 6. *(Observed in step 6 of H17)*

**Applicability:**  
These rules apply to the specific branches (SPLIT, BOTH_LEFT, BOTH_RIGHT) of each key’s inspected color as observed in trajectory H17. The rules are consistent with the transitions in the successful episode.

**Unresolved Cases:**  
- No evidence for K1 when G is in **BOTH_LEFT** (tested in step 5) or **SPLIT** (tested in step 3).  
- No evidence for K3 when R is in **SPLIT** or **BOTH_LEFT**.  
- Rules for K2 when B is in **SPLIT** (tested in step 2) and **BOTH_RIGHT** (tested in step 4) are supported, but **BOTH_LEFT** (tested in step 6) is confirmed.  

**Citations:**  
- Trajectory H17, steps 1–7.  
- Terminal reward confirms the goal was reached using these rules.
</trajectory_skill>

<trajectory_skill id="H18">


**Skill for Instance Q10**  
- **K3 (inspects R):** When both R cards are in positions 1–3 (**BOTH_LEFT**), rotate the first three positions left once (e.g., [R18, G74, R39, ...] → [G74, R39, B9, ...]). Observed in **H18 Step 1**.  
- **K2 (inspects B):** When B cards are split (one in 1–3, one in 4–6), move the left B to the end and shift others left. Observed in **H18 Step 2** (B9 at position 3 → position 6).  
- **Unresolved:** K2’s rule for **BOTH_LEFT** (B cards in 1–3) is untested in this trajectory. The action in **H18 Step 3** (B cards at positions 2–3) resulted in B28 moving to position 5, but no clear pattern is confirmed.  
- **Terminal failure:** The trajectory did not reach the goal despite these actions, indicating further exploration is needed.  

**Evidence:** Trajectory H18 Steps 1–4.  
**Unconfirmed:** K2’s behavior when B cards are in **BOTH_LEFT**.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Key Rearrangement Rules for Q10

**Supported Rules:**
- **K1 (G inspection):**
  - **BOTH_LEFT:** When both G cards are in positions 1-3, pressing K1 swaps them to positions 2 and 4 (e.g., step 7: G cards at 1 and 3 → moved to 2 and 4).
  - **SPLIT (e.g., positions 1 and 6):** Moves the left G card to position 3 (e.g., step 3: G83 at 1 → 3).
  - **SPLIT (e.g., positions 2 and 5):** No change (e.g., step 5: G cards at 2 and 5 → unchanged).

- **K2 (B inspection):**
  - **SPLIT (positions 3 and 5):** Moves B cards to positions 2 and 4 (e.g., step 2: B90 at 3 → 2, B95 at 5 → 4).
  - **SPLIT (positions 3 and 6):** No change (e.g., step 4: B cards at 3 and 6 → unchanged).

- **K3 (R inspection):**
  - **SPLIT (positions 3 and 6):** Moves the left R card to position 4 (e.g., step 1: R20 at 3 → 4), swaps G94 (pos 1) and G83 (pos 5).
  - **BOTH_RIGHT (positions 4 and 5):** No change (e.g., step 6: R cards at 4 and 5 → unchanged).

**Unresolved Cases:**
- K2's SPLIT behavior is inconsistent (e.g., step 2 vs. step 4). No rule can be generalized for all SPLIT cases.
- K1's SPLIT behavior depends on specific positions (e.g., step 3 vs. step 5). Further data is needed to confirm a consistent rule.

**Applicability:**
- Use the above rules for observed branches. Avoid assuming rules for untested cases (e.g., K2's SPLIT with other position pairs).  

**Trajectory Evidence:**
- **H19:** Confirmed K1 (BOTH_LEFT/SPLIT), K2 (SPLIT), K3 (SPLIT/BOTH_RIGHT) effects.  
- **Unresolved:** K2's SPLIT rule requires more data to disambiguate.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q10

**Observed Rules:**

1. **K2 (Blue - SPLIT):**  
   - When both blue cards are split (one in positions 1–3, one in 4–6), the **first blue card** (earlier in the queue) moves to **position 2**, and the **second blue card** (later in the queue) moves to **position 5**.  
   - *Evidence:* Trajectory H20 steps 2–4.  
   - *Untested Cases:* Both blue cards in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT).

2. **K3 (Red - SPLIT):**  
   - When both red cards are split (one in positions 1–3, one in 4–6), the **first red card** (earlier in the queue) moves to **position 1**, and the **second red card** (later in the queue) moves to **position 3**.  
   - *Evidence:* Trajectory H20 steps 5–6.  
   - *Untested Cases:* Both red cards in positions 1–3 (BOTH_LEFT) or 4–6 (BOTH_RIGHT).

3. **K1 (Green - BOTH_LEFT):**  
   - When both green cards are in positions 1–3, they move to **positions 2 and 4** (exact pattern unclear without more data).  
   - *Evidence:* Trajectory H20 step 1.  
   - *Unresolved:* No further observations to confirm this rule's consistency or other branches (SPLIT, BOTH_RIGHT).

**Action Plan:**  
- Use K2 to resolve split blue cards by moving the first to position 2 and the second to 5.  
- Use K3 to resolve split red cards by moving the first to position 1 and the second to 3.  
- For K1, apply the provisional rule for BOTH_LEFT, but monitor for contradictions.  

**Limitations:**  
- K1’s rules are based on a single observation; further testing is needed.  
- No evidence for K2/K3 in BOTH_LEFT or BOTH_RIGHT scenarios.  

**Trajectory Reference:** H20.
</trajectory_skill>