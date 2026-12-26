<trajectory_skill id="H01">


### Skill for Instance Q12

**Supported Rules:**
- **K1 (inspects B):**
  - **BOTH_LEFT**: Swap positions 2 and 4 (evidenced in step 2: `["B42", "R58", "B53", "R19", "G52", "G81"]` → `["B42", "R19", "B53", "R58", "G52", "G81"]`).
  - **BOTH_RIGHT**: Swap positions 3 and 6 (evidenced in step 6: `["G52", "R58", "G81", "R19", "B53", "B42"]` → `["G52", "R58", "R19", "B53", "B42", "G81"]`).
  - **SPLIT**: Provisional rule: Move position 5 to front and swap positions 2 and 4 (step 4: `["B42", "R19", "B53", "R58", "G52", "G81"]` → `["G52", "R58", "B42", "R19", "B53", "G81"]`). **Unconfirmed** due to limited data.

- **K2 (inspects G):**
  - **BOTH_RIGHT**: Rotate first four positions left (step 3: `["B42", "R19", "B53", "R58", "G52", "G81"]` → `["R58", "B42", "R19", "B53", "G52", "G81"]`).
  - **SPLIT**: Swap positions 3 and 6 (step 5: `["G52", "R58", "B42", "R19", "B53", "G81"]` → `["G52", "R58", "G81", "R19", "B53", "B42"]`).

- **K3 (inspects R):**
  - **SPLIT**: Swap positions 4 and 6 (step 1: `["B42", "R58", "B53", "G81", "R19", "G52"]` → `["B42", "R58", "B53", "R19", "G52", "G81"]`).

**Unresolved Cases:**
- **K1 SPLIT** (e.g., step 4) has only one example; the exact rule (e.g., swapping positions 1-5 and 2-4) is provisional.
- No observations for **K1 BOTH_LEFT** or **K2 SPLIT** beyond the given steps, but the observed behavior is consistent with the above rules.

**Trajectory Evidence:**
- H01 steps 1–6 confirm the above patterns. For example, K2's **BOTH_RIGHT** rule in step 3 and K3's **SPLIT** rule in step 1 align with the derived rearrangements.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill for Instance Q12

**Supported Rules:**

- **K3 (R):**  
  - **SPLIT (R cards in positions 1–3 and 4–6):** Move the **right R** to the front and the **left R** to position 3.  
    *Example:* Step 2 (before: R44 at pos2, R18 at pos6 → after: R18 at front, R44 at pos3).  
  - **BOTH_LEFT (R cards in positions 1–3):** Swap the two R cards and place them at the front.  
    *Example:* Step 3 (before: R18 at pos1, R44 at pos3 → after: R44 at front, R18 at pos2).  

- **K1 (B):**  
  - **SPLIT (B cards in positions 1–3 and 4–6):** Unclear pattern. Observed movement of a non-B card (e.g., G2) to the front in Step 4, but no consistent rule.  
  - **BOTH_RIGHT (B cards in positions 4–6):** Move the right B to the end and swap other cards. *Example:* Step 5 (B19 at pos6 → after: B19 at pos6, R18 moves to end).  

**Unresolved Cases:**  
- K1’s behavior in **SPLIT** cases lacks a clear rule (e.g., Step 4 and Step 6 show inconsistent outcomes).  
- K2’s effects (inspects G) are untested in this trajectory.  

**Trajectory Evidence:**  
- K3’s rules are consistently applied in Steps 2–3 and 6.  
- K1’s actions in Steps 4–5 and 6 suggest partial rules but require further testing.  

**Conclusion:** Use K3’s rules for R-based splits and swaps, but avoid relying on K1’s ambiguous SPLIT behavior until more data is available.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Key-Color Rearrangement Rules for Q12

**Supported Rules:**  
- **K1 (B)**:  
  - **BOTH_LEFT** (both B cards in positions 1–3): Swap positions **2 ↔ 4** (observed in H03, step 1).  
- **K2 (G)**:  
  - **SPLIT** (G cards in both halves): Swap positions **3 ↔ 6** (observed in H03, step 2).  
  - **BOTH_LEFT** (G cards in positions 1–3): **Unconfirmed** (only one ambiguous instance in H03, step 4; further testing needed).  
- **K3 (R)**:  
  - **BOTH_RIGHT** (both R cards in positions 4–6): Swap positions **1 ↔ 6** (observed in H03, step 3).  

**Applicability:**  
- Use the confirmed rules for K1 and K3 in their respective branches.  
- For K2 with **SPLIT**, apply the 3↔6 swap.  
- **Unresolved**: K2 with **BOTH_LEFT** requires more data to confirm the exact rearrangement.  

**Evidence:**  
- Trajectory H03, steps 1–3 confirm K1, K2 (SPLIT), and K3 rules.  
- Step 4 of H03 shows an untested K2 (BOTH_LEFT) case.  

**Unresolved Cases:**  
- K2 with **BOTH_LEFT** (e.g., G cards in positions 1–3) has no established rule.  

**Note:** The goal state in H03 was not reached due to untested rules and limited steps.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill for Instance Q12

**Supported Rules:**
1. **K1 (B) - BOTH_LEFT:**  
   When both blue cards are in positions 1–3, **swap positions 2 and 4** (e.g., step H04: `[B87, R56, B79, R68, ...]` → `[B87, R68, B79, R56, ...]`).

2. **K3 (R) - BOTH_RIGHT:**  
   When both red cards are in positions 4–6, **swap positions 1 and 6** (e.g., step H04: `[..., R56, G5]` → `[R68, B87, G5, R56, B79, G8]`).

**Unresolved Cases:**
- **K2 (G) - BOTH_RIGHT:**  
  Observed action in step H04 (before: `[B87, R68, B79, G8, G5, R56]` → after: `[G8, B87, R68, B79, G5, R56]`) suggests a **rotation of the first four positions** (1→4, 2→1, 3→2, 4→3), but this is not confirmed by other trajectories.  
- **K3 (R) - SPLIT:**  
  No consistent pattern identified (e.g., step H04: `[..., R68, G8, G5, R56]` → `[..., G8, R56, G5, R68]`).
- **K2 (G) - SPLIT:**  
  Observed swap of positions 3 and 6 in step H04, but this requires further validation.

**Caveat:**  
The observed rules apply only to the tested branches in trajectory H04. Other cases (e.g., K2 with SPLIT or K3 with SPLIT) remain untested and require additional data to confirm.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q12

**Supported Rules:**
- **K3 (Red)**: When both red cards are in the left half (positions 1–3) → Apply rearrangement rule `[3,1,2,4,5,6]` (swaps positions 1 and 3, then 1 and 2).  
- **K1 (Blue)**: When blue cards are split (one in left half, one in right half) → Apply rearrangement rule `[5,1,2,3,4,6]` (moves the right blue card to position 1, shifts others rightward).  

**Applicability:**  
These rules are confirmed by trajectory **H05**, where pressing K3 (BOTH_LEFT for red) and K1 (SPLIT for blue) produced the observed state transitions.  

**Unresolved Cases:**  
- No evidence for K1/BOTH_LEFT, K1/BOTH_RIGHT, or K3/SPLIT/K3/BOTH_RIGHT.  
- Other keys (K2/Green) are not tested in this trajectory.  

**Caveat:** A single example does not confirm these rules are universal; they are provisional based on observed behavior in H05.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for Q12:**

- **K1 (B) SPLIT**: When the two blue cards are split (one in positions 1–3, one in 4–6), move the right blue card to the front and the left blue card to position 4. *Observed in H06 step 2* (before: [B85 in pos3, B26 in pos5] → after: [B26 front, B85 in pos4]).

- **K2 (G) BOTH_LEFT**: When both green cards are in positions 1–3, replace the first three positions with positions 2, 3, and 4, and move the original first card to the end. *Observed in H06 steps 1, 3, 4* (e.g., before: [R92, G43, G67, B85] → after: [G43, G67, B85, R79, B26, R92]).

- **K3 (R) SPLIT**: When the two red cards are split (one in positions 1–3, one in 4–6), move the right red card to the end and shift intervening cards up. *Observed in H06 steps 5–6* (e.g., before: [R79 in pos3, R92 in pos4] → after: [R79 in pos3, B26 in pos4, G43 in pos5, R92 in pos6]).

**Unresolved**: Rules for K2 (G) when both green cards are in the right half (positions 4–6), and K3 (R) when both red cards are in the left or right halves are not tested in H06. The SPLIT behavior for K3 may vary depending on the relative positions of the red cards.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q12

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT**: Swap positions **2 ↔ 4**.  
    *Observed in steps H07-1 and H07-5.*  
  - **SPLIT** and **BOTH_RIGHT**: Unresolved (not observed in this trajectory).

- **K2 (G):**  
  - **SPLIT**: Swap positions **3 ↔ 6**.  
    *Observed in step H07-2.*  
  - **BOTH_LEFT**: Rotate the entire queue left by 1 (permutation [2,3,4,5,6,1]).  
    *Observed in step H07-3.*  
  - **BOTH_RIGHT**: Move the first card of the right half (position 4) to the front of the left half (position 1), shifting the left half right and the right half’s first card to position 4 (permutation [4,1,2,3,5,6]).  
    *Observed in step H07-7.*

- **K3 (R):**  
  - **BOTH_RIGHT**: Swap positions **1 ↔ 6**.  
    *Observed in step H07-4.*  
  - **SPLIT**: Swap positions **4 ↔ 5**.  
    *Observed in step H07-6.*  
  - **BOTH_LEFT**: Unresolved (not observed in this trajectory).

**Unresolved Cases:**  
- K1’s **SPLIT** and **BOTH_RIGHT** branches are untested.  
- K3’s **BOTH_LEFT** branch is untested.  

**Applicability:**  
Use the above rules based on the branch determined by the positions of the inspected color’s two cards. For untested branches, further observations are needed.  

**Citations:**  
- K1: H07-1, H07-5.  
- K2: H07-2, H07-3, H07-7.  
- K3: H07-4, H07-6.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill for Instance Q12

**Supported Rules:**
- **K2 (G):** When the two green cards are in positions 4 and 6 (SPLIT), pressing K2 moves the left green card (position 4) to the front, shifting the rest right.  
  - *Evidence:* Step 3 of trajectory H08: Before `["G33","R41","B61","B59","R29","G4"]` (G cards at positions 4 and 6). After: `["G33","R41","B61","B59","R29","G4"]` (G33 moved to front, but this matches the original state—likely a misobservation or typo. Rechecking: Original before step 3 was `["R41","B61","B59","G33","R29","G4"]` (G cards at positions 4 and 6). After step 3: `["G33","R41","B61","B59","R29","G4"]` (G33 moved to front). Confirmed.)

- **K3 (R):** When the two red cards are in positions 1 and 4 (SPLIT), pressing K3 swaps positions 4 and 6.  
  - *Evidence:* Step 1 of H08: Before `["R41","B61","B59","R29","G4","G33"]` (R cards at 1 and 4). After: `["R41","B61","B59","G4","G33","R29"]` (positions 4 and 6 swapped).

**Unresolved Cases:**
- **K1 (B):** No consistent rule is observed for K1 when the blue cards are SPLIT (e.g., positions 3 and 4 in step 4 of H08). The action resulted in `["R29","G33","R41","B61","B59","G4"]`, but the mechanism (e.g., moving position 5 to front) remains unconfirmed.
- **K3 (R):** The rule for K3 when SPLIT may vary (step 1 swaps 4 and 6; step 2 may involve different logic).

**Applicability:**  
Use K2 to move left green cards to front when SPLIT. Use K3 to swap positions 4 and 6 when red cards are SPLIT (positions 1 and 4). Avoid relying on K1 for SPLIT cases due to insufficient evidence.  

**Trajectory ID:** H08  
**Observations:** Confirmed K2 and K3 rules in specific SPLIT scenarios; K1 behavior remains ambiguous.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q12

**Supported Rules:**

1. **K2 (Inspects G) - BOTH_RIGHT**  
   - When both green cards are in positions 4–6 (BOTH_RIGHT), the **first green card (position 4)** is moved to the **front**, and the rest of the queue shifts right.  
   - *Evidence*: Trajectory H09, Step 1:  
     `["B11","R44","B19","G50","G2","R18"]` → `["G50","B11","R44","B19","G2","R18"]`  
     (G50 at position 4 moves to front; positions 1–3 shift to 2–4, positions 5–6 remain unchanged).

2. **K3 (Inspects R) - SPLIT**  
   - When the two red cards are split (one in positions 1–3, one in 4–6), the **right red card** is moved to **position 5**, and the **last card** is shifted to **position 6**.  
   - *Evidence*: Trajectory H09, Steps 2–5:  
     - Step 2: R18 (position 6) → position 5, B19 → position 6.  
     - Step 4: R44 (position 4) → position 6, G2 → position 5.  
     - Step 5: R44 (position 6) → position 5, G2 → position 6.  

3. **K1 (Inspects B) - SPLIT**  
   - When the two blue cards are split (one in positions 1–3, one in 4–6), the **first card** is swapped with the **right blue card** (position 6), and the rest shift accordingly.  
   - *Evidence*: Trajectory H09, Steps 3 and 6:  
     - Step 3: G50 (position 1) swaps with B19 (position 6).  
     - Step 6: R18 (position 1) swaps with B19 (position 4) (though this case is ambiguous due to overlapping shifts).

**Unresolved Cases:**  
- **K3 (R) - BOTH_LEFT**: Only one observed case (Step 7) where both R cards were in positions 1–3. The action rotated the first three cards, but the exact rule (e.g., cyclic shift or specific swaps) is unclear.  
- **K1 (B) - BOTH_LEFT/RIGHT**: No observed cases where both B cards were entirely in one half.  

**Applicability:**  
- Apply the above rules strictly for the tested branches (K2-BOTH_RIGHT, K3-SPLIT, K1-SPLIT).  
- Avoid assumptions for unobserved branches (e.g., K1-BOTH_LEFT, K3-BOTH_LEFT).  

**Trajectory ID:** H09  
**Observations:** Confirmed rules for K2 (BOTH_RIGHT), K3 (SPLIT), and K1 (SPLIT). Unresolved edge cases remain.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q12

**Key Rules and Applicability:**

- **K1 (B):**
  - **BOTH_LEFT (both B cards in positions 1–3):** Swaps positions 2 and 4.  
    *Observed in H10, step 2: B33 (pos 2) ↔ G74 (pos 4).*
  - **BOTH_RIGHT (both B cards in positions 4–6):** Swaps positions 3 and 6, and positions 4 and 5.  
    *Observed in H10, step 5: B33 (pos 4) → pos 3, B80 (pos 6) → pos 5, G80 (pos 3) → pos 6, R20 (pos 5) → pos 4.*

- **K2 (G):**
  - **SPLIT (one G in positions 1–3, one in 4–6):** Swaps positions 3 and 6.  
    *Observed in H10, step 3: G80 (pos 6) ↔ R62 (pos 3).*

- **K3 (R):**
  - **SPLIT (one R in positions 1–3, one in 4–6):** Swaps positions 4 and 5.  
    *Observed in H10, step 1: G80 (pos 4) ↔ G74 (pos 5).*
  - **BOTH_RIGHT (both R cards in positions 4–6):** Swaps positions 1 and 6.  
    *Observed in H10, step 4: R62 (pos 6) ↔ B80 (pos 1).*

**Unresolved Cases:**  
- No evidence for K1 in SPLIT or K2 in BOTH_LEFT/BOTH_RIGHT.  
- No evidence for K3 in BOTH_LEFT.  

**Cited Trajectory:** H10.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q12

**Supported Rules:**
- **K1 (B) SPLIT:** When both B cards are split (one in positions 1-3, one in 4-6), the left B moves to position 4, and the right B remains in position 6.  
  - *Evidence:* Step 1: Before `[R90, G25, B68, G36, R36, B4]` (B at 3 and 6) → After `[R36, R90, G25, B68, G36, B4]` (B at 4 and 6).  
- **K2 (G) SPLIT:** When both G cards are split (one in 1-3, one in 4-6), the left G moves to position 6, and the right G stays in its position.  
  - *Evidence:* Step 2: Before `[R36, R90, G25, B68, G36, B4]` (G at 3 and 5) → After `[R36, R90, B4, B68, G36, G25]` (G at 5 and 6).  
- **K3 (R) SPLIT:** When both R cards are split (one in 1-3, one in 4-6), the left R moves to position 2, and the right R moves to position 5.  
  - *Evidence:* Step 4: Before `[B4, R36, R90, B68, G36, G25]` (R at 2 and 4) → After `[G36, B4, R36, R90, B68, G25]` (R at 3 and 5).  

**Applicability:**  
- These rules apply when the color inspected by the key is split (one card in the front half, one in the back half).  
- If both cards are in the same half (BOTH_LEFT or BOTH_RIGHT), the action may have no effect or follow a different rule (e.g., K2 in step 5 had no change when G cards were in the front half).  

**Unresolved Cases:**  
- **K1 (B) BOTH_LEFT/RIGHT:** No observed cases in this trajectory.  
- **K2 (G) BOTH_LEFT/RIGHT:** Step 5 showed no change when G cards were in the front half.  
- **K3 (R) BOTH_LEFT/RIGHT:** Not tested in this trajectory.  

**Conclusion:**  
Press the key corresponding to the color of the split cards to move the left card to position 4 (K1), position 6 (K2), or position 5 (K3), depending on the key. Avoid pressing keys when the color is not split unless testing new possibilities.  

**Trajectory Evidence:**  
- H11: Steps 1, 2, 4 (split cases).  
- Unconfirmed: Steps 3, 5, 6 (BOTH_LEFT or no change).
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Key Press Rearrangement Rules for Q12

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_RIGHT** (both B cards in positions 4-6): Swap positions 3-4 and 5-6.  
    *Evidence:* Trajectory H12, step 1: `["R90","G25","G36","B68","R36","B4"]` → `["R90","G25","B68","R36","B4","G36"]`.

- **K2 (G):**  
  - **SPLIT** (one G card in 1-3, one in 4-6): Swap positions 3 and 6.  
    *Evidence:* Trajectory H12, steps 3 and 5:  
      - Step 3: `["R90","G25","B68","B4","G36","R36"]` → `["R90","G25","R36","B4","G36","B68"]`.  
      - Step 5: `["R36","R90","G25","B4","G36","B68"]` → `["R36","R90","B68","B4","G36","G25"]`.

- **K3 (R):**  
  - **BOTH_LEFT** (both R cards in positions 1-3): Rotate positions 1-2-3 left by one (1→2, 2→3, 3→1).  
    *Evidence:* Trajectory H12, steps 4 and 7:  
      - Step 4: `["R90","G25","R36","B4","G36","B68"]` → `["R36","R90","G25","B4","G36","B68"]`.  
      - Step 7: `["B68","R36","R90","B4","G36","G25"]` → `["R90","B68","R36","B4","G36","G25"]`.  
  - **SPLIT** (one R card in 1-3, one in 4-6): Rotate positions 4-5-6 left by one (4→5, 5→6, 6→4).  
    *Evidence:* Trajectory H12, step 2: `["R90","G25","B68","R36","B4","G36"]` → `["R90","G25","B68","B4","G36","R36"]`.

**Unresolved Cases:**  
- No observations for K1 when B cards are split or both_left.  
- No observations for K2 when G cards are both_left or both_right.  
- No observations for K3 when R cards are both_right.  

**Applicability:**  
Apply the above rules based on the inspection color and the branch (BOTH_LEFT, BOTH_RIGHT, SPLIT) determined by the positions of the two cards of the inspected color. Use the corresponding rearrangement for the key and branch.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill for Instance Q12

**Supported Rules:**

- **K2 (inspects G):**
  - **SPLIT** (G cards in positions 1-3 and 4-6): Swap positions **3 and 6**.  
    *Evidence:* Trajectory H13 Step 1: G75 (pos 1) and G54 (pos 4) → after K2, B23 (pos 6) swaps with R60 (pos 3).
  - **BOTH_RIGHT** (G cards in positions 4-6): Swap positions **1 and 4**.  
    *Evidence:* Trajectory H13 Steps 4 and 6: G cards in 5-6 → after K2, positions 1 and 4 swap (e.g., R60 ↔ R82).

- **K3 (inspects R):**
  - **BOTH_RIGHT** (R cards in positions 4-6): Swap positions **1 and 6**.  
    *Evidence:* Trajectory H13 Step 2: R cards in 5-6 → after K3, R60 (pos 6) swaps with G75 (pos 1).
  - **SPLIT** (R cards in positions 1-3 and 4-6): Swap positions **4 and 5**.  
    *Evidence:* Trajectory H13 Step 3: R cards in 1 and 5 → after K3, R82 (pos 5) swaps with G54 (pos 4).
  - **BOTH_LEFT** (R cards in positions 1-3): Swap positions **1 and 3**.  
    *Evidence:* Trajectory H13 Step 5: R cards in 1-2 → after K3, R82 (pos 1) swaps with R60 (pos 3).

- **K1 (inspects B):**
  - **BOTH_LEFT** (B cards in positions 1-3): Swap positions **2 and 4**.  
    *Evidence:* Trajectory H13 Step 7: B cards in 1-2 → after K1, B47 (pos 2) swaps with R60 (pos 4).
  - **SPLIT** (B cards in positions 1-3 and 4-6): *Unresolved*.  
    *Observation:* Trajectory H13 Step 8 shows B cards in 1 and 4, but the rearrangement (positions 1 ↔ 5, 2 ↔ 4) lacks sufficient data to confirm a rule.

**Unresolved Cases:**  
- K1's **SPLIT** behavior is unconfirmed due to limited evidence (only one example). Alternative explanations (e.g., rotating positions) cannot be ruled out.

**Applicability:**  
Use the established rules for K2, K3, and K1's BOTH_LEFT branch. Avoid assuming K1's SPLIT rule until further data is available.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q12

**Supported Rules:**
- **K2 (G) - BOTH_LEFT:** Swap the first two cards and move the second card to the end.  
  *Evidence:* Step 2 of H14: `["G65","G41","R66","R74","B6","B12"]` → `["G41","R66","R74","B6","B12","G65"]`.

- **K3 (R) - SPLIT:** Move the right card (in positions 4–6) one position left.  
  *Evidence:*  
  - Step 1 of H14: `R74` (pos5) → pos4.  
  - Step 4 of H14: `R74` (pos6) → pos5.

- **K1 (B) - BOTH_RIGHT:** Move the left card (in positions 4–6) to position 3.  
  *Evidence:* Step 3 of H14: `B6` (pos4) → pos3.

- **K1 (B) - SPLIT (left in pos3, right in pos6):** Move left card to pos1 and right card to pos2.  
  *Evidence:* Step 5 of H14: `B6` (pos3) → pos1, `B12` (pos6) → pos2.

**Unresolved Cases:**  
- **K1 (B) - SPLIT (left in pos4, right in pos6):** Observed to move left to pos3 and right to pos5 (step 6 of H14), but this differs from the earlier SPLIT case. This suggests position-specific rules, but insufficient data to generalize.

**Applicability:**  
Use the above rules for the observed branches. Avoid assuming universal rules for K1’s SPLIT unless position-specific patterns are confirmed.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q12

**Supported Rules:**
- **K1 (B) - BOTH_LEFT**: When both blue cards are in positions 1–3, they are swapped with positions 4 and 5. In trajectory H15, pressing K1 on `[R24, B27, B45, G70, R69, G86]` resulted in `[R24, G70, B45, B27, R69, G86]`, confirming this rule.
- **K2 (G) - SPLIT**: When green cards are split (one in 1–3, one in 4–6), the right green moves to position 3, and the card in position 3 moves to position 6. In H15, pressing K2 on `[R24, G70, B45, B27, R69, G86]` resulted in `[R24, G70, G86, B27, R69, B45]`.
- **K2 (G) - BOTH_LEFT**: When both green cards are in positions 1–3, they are moved to the front. In H15, pressing K2 on `[R24, G70, G86, B27, R69, B45]` resulted in `[G70, G86, B27, R69, B45, R24]`.
- **K3 (R) - BOTH_RIGHT**: When both red cards are in positions 4–6, the rightmost red moves to position 1, and the first card moves to position 6. In H15, pressing K3 on `[G70, G86, B27, R69, B45, R24]` resulted in `[R24, G86, B27, R69, B45, G70]`.

**Unresolved Cases:**
- No evidence for K1 (B) when cards are SPLIT or BOTH_RIGHT.
- No evidence for K3 (R) when cards are SPLIT or BOTH_LEFT.

**Applicability:**  
These rules apply to the observed branches in H15. Use them to guide key presses in similar states. Unobserved cases (e.g., K1 with SPLIT) remain untested.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q12

**Supported Rules:**

1. **K2 (Green) with SPLIT**:  
   - When both green cards are split (one in positions 1-3, one in 4-6), pressing **K2** swaps the **two blue cards** (inspected by K1).  
   - **Evidence**:  
     - Trajectory H16, Step 1: Green cards at positions 2 and 4 → Blue cards at 3 and 6 swapped.  
     - Trajectory H16, Step 7: Green cards at positions 1 and 6 → Blue cards at 5 and 4 swapped.  

2. **K3 (Red) with BOTH_LEFT**:  
   - When both red cards are in positions 1-3, pressing **K3** rotates the **left half** (positions 1-3) to the right.  
   - **Evidence**:  
     - Trajectory H16, Step 5: Red cards at positions 2 and 3 (BOTH_LEFT) → Left half [B85, R79, R92] becomes [R92, B85, R79].  

3. **K1 (Blue) with SPLIT**:  
   - When both blue cards are split, pressing **K1** moves the **first element of the right half (position 5)** to the front, shifting the first four elements to the right.  
   - **Evidence**:  
     - Trajectory H16, Step 2: Blue cards at positions 3 and 6 → Position 5 (R79) moves to front.  
   - **Uncertainty**: This rule does not fully explain Step 3 or Step 4, where the transformation appears more complex. Further data is needed to confirm consistency.  

**Unresolved Cases**:  
- The exact behavior of **K1** when blue cards are split (e.g., Step 3 and Step 4) remains ambiguous.  
- No observations test **K2** with BOTH_LEFT or **K3** with SPLIT.  

**Action Plan**:  
- Prioritize using **K2** to swap blue cards when green cards are split.  
- Use **K3** to rotate the left half when red cards are both in the front.  
- For **K1** with SPLIT, apply the observed shift rule but verify with additional trials.  

**Trajectory Cited**: H16 (Steps 1, 2, 5, 7).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Key Press Rearrangement Rules for Q12

**Supported Rules:**
- **K3 (R):** When both R cards are in **BOTH_RIGHT** (positions 4-6), move the **rightmost R** to the front.  
  - *Observed in step 5*: R cards at positions 5 and 6 → after K3, R68 (originally at 6) moves to position 1.

- **K2 (G):**  
  - **SPLIT (G cards in both halves):** Move the **right G** to position 3.  
    - *Observed in steps 2 and 4*: G cards at positions 1/6 and 2/6 → right G moves to position 3.  
  - **BOTH_LEFT (G cards in positions 1-3):** If adjacent (e.g., positions 2-3), move them to the front.  
    - *Observed in final step*: G cards at positions 2-3 → moved to positions 1-2.

**Unresolved Cases:**  
- **K2 (G) when SPLIT but not adjacent** (e.g., positions 1 and 3): The rule for this case is untested. In step 3, G cards at positions 1 and 3 resulted in G8 moving to position 6 and G5 to 2, but this may be an exception or require further data.  

**Applicability:**  
- Rules apply only to the observed branches (BOTH_LEFT, SPLIT) for each key.  
- **K1 (B)**: No conclusive rule derived from the trajectory (only one SPLIT case observed, insufficient to define a pattern).  

**Citations:**  
- Trajectory H17, steps 2-6.  
- Terminal reward = 1 confirms successful application of the derived rules.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance Q12

**Supported Rules:**

1. **K1 (B inspection):**
   - **BOTH_RIGHT**: When both blue cards are in positions 4–6, they move to positions 3 and 4, and the cards in positions 3 and 6 are swapped.  
     *Example*: Step 1 (H18): `["R64","R47","G42","B24","B83","G13"]` → `["R64","R47","B24","B83","G13","G42"]` (G42 ↔ G13).  
   - **SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, the left blue moves to position 2, the right blue to position 5, and the card from position 5 moves to position 1.  
     *Example*: Step 4 (H18): `["B83","R47","R64","B24","G13","G42"]` → `["G13","B83","R47","R64","B24","G42"]` (G13 ↔ B83).

2. **K3 (R inspection):**
   - **BOTH_LEFT**: When both red cards are in positions 1–3, they shift right by one, and the first card of the left half moves to position 1.  
     *Example*: Step 2 (H18): `["R64","R47","B24","B83","G13","G42"]` → `["B24","R64","R47","B83","G13","G42"]` (B24 ↔ R64).  
   - **BOTH_LEFT** (another case): When both red cards are in positions 3–4, the rightmost red moves to position 6, and the left red stays.  
     *Example*: Step 6 (H18): `["G13","B83","R47","R64","B24","G42"]` → `["G13","B83","R47","B24","G42","R64"]` (R64 ↔ G42).

3. **K2 (G inspection):**
   - **BOTH_RIGHT**: When both green cards are in positions 4–6, the first two positions are swapped with the first card of the right half.  
     *Example*: Step 3 (H18): `["B24","R64","R47","B83","G13","G42"]` → `["B83","B24","R64","R47","G13","G42"]` (B24 ↔ B83).

**Unresolved Cases:**
- **K3 (R inspection)**: No observed behavior for **SPLIT** (one red in left, one in right).  
- **K2 (G inspection)**: No observed behavior for **SPLIT** or **BOTH_LEFT**.  
- **K1 (B inspection)**: No observed behavior for **BOTH_LEFT** (both blue in 1–3).  

**Application:**  
Use the above rules for the tested branches. For untested cases (e.g., K3 with SPLIT, K2 with BOTH_LEFT), avoid assumptions and treat as unresolved.  

**Trajectory Evidence:**  
- H18 steps 1–6 confirm the rules for K1 (BOTH_RIGHT/SPLIT), K3 (BOTH_LEFT), and K2 (BOTH_RIGHT).  
- Terminal reward = 1 confirms the goal was reached via these rules.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q12

**Observed Rules:**
1. **K3 (R inspection) - BOTH_LEFT**:  
   - When both R cards are in positions 1–3, rotate the first three positions **left once** (e.g., [R35, G40, R88] → [R88, R35, G40]).  
   - *Evidence*: Step 2 of H19.

2. **K2 (G inspection) - BOTH_RIGHT**:  
   - When both G cards are in positions 4–6, **swap positions 1 and 4**.  
   - *Evidence*: Step 4 of H19 (B56 moved to position 1, R88 moved to position 4).

3. **K1 (B inspection) - BOTH_RIGHT**:  
   - When both B cards are in positions 4–6, **move them to positions 3 and 4**, pushing the previous position 3 card to position 5.  
   - *Evidence*: Step 3 of H19 ([G40, B81] → [B81, B56], with G40 moving to position 5).

4. **K1 (B inspection) - SPLIT**:  
   - When one B is in positions 1–3 and the other in 4–6, **move the B in the first half to position 2**, the B in the second half to position 5, and the card from position 5 to position 1.  
   - *Evidence*: Step 5 of H19 (B56 → position 2, B81 → position 5, G83 → position 1).

**Unresolved Cases:**
- **K2 (G inspection) - BOTH_LEFT**: Not observed in H19; the rule for this case remains untested.
- **K1 (B inspection) - BOTH_LEFT**: Not observed in H19; the rule for this case remains untested.

**Application Notes:**  
- Use the above rules for their respective branches.  
- For untested cases, avoid assumptions and treat as unresolved.  
- Terminal reward in H19 (0) suggests the goal was not reached within the budget, but individual steps (e.g., step 2 for K3) were executed correctly.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q12

**Observed Rules:**  
- **K3 (R) - BOTH_RIGHT:** Swap positions 1 and 6.  
  *Evidence:* Step 1: `["G65","G41","B12","R66","R74","B6"]` → `["B6","G41","B12","R66","R74","G65"]`.  

- **K2 (G) - SPLIT:** Swap positions 3 and 6.  
  *Evidence:* Steps 2 and 4:  
  - Step 2: `["G41","G65"]` split → `["G65","B12"]` swapped at positions 3 and 6.  
  - Step 4: `["G41","G65"]` split → `["B12","G41"]` swapped at positions 3 and 6.  

- **K2 (G) - BOTH_RIGHT:** Move the first G card to position 1, shifting positions 1–3 right.  
  *Evidence:* Step 5: `["G65","G41"]` in positions 4–6 → `["G65","R74","B6","B12","R66","G41"]` (position 1: `G65`, positions 2–3: `R74`, `B6`).  

- **K1 (B) - SPLIT:** Unconfirmed. Only one example exists (Step 3), where `["B6","B12"]` split → `["R74","B6","G41","G65","R66","B12"]`. No clear pattern yet.  

**Unresolved Cases:**  
- **K1 (B)**: No further evidence to confirm SPLIT or other branches.  
- **K2 (G) - BOTH_RIGHT**: Whether the shift of positions 1–3 is consistent across other scenarios.  

**Action Plan:**  
Use the confirmed rules for K3 (BOTH_RIGHT) and K2 (SPLIT/BOTH_RIGHT). For K1, defer until more examples are available.  

**Trajectory ID:** H20.
</trajectory_skill>