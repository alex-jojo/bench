<trajectory_skill id="H01">


### Skill for Instance Q03

**Supported Rules:**

- **K1 (inspects G):**
  - **BOTH_LEFT** (both G cards in positions 1–3): Swap positions **1 ↔ 5** (observed in step 6, trajectory H01).
  - **SPLIT** (one G in left, one in right): Swap positions **1 ↔ 3** (observed in step 4, trajectory H01).

- **K2 (inspects R):**
  - **BOTH_LEFT** (both R cards in positions 1–3): Swap positions **1 ↔ 6** (observed in steps 1–2, trajectory H01).
  - **BOTH_RIGHT** (both R cards in positions 4–6): Swap positions **2 ↔ 6** (observed in step 5, trajectory H01).

- **K3 (inspects B):**
  - **BOTH_LEFT** (both B cards in positions 1–3): Swap positions **3 ↔ 5** (observed in step 3, trajectory H01).
  - **SPLIT** (one B in left, one in right): **Unconfirmed**. Observed conflicting outcomes: 
    - Swap **1 ↔ 6** (step 7, trajectory H01).
    - No change (step 8, trajectory H01). 

**Unresolved Cases:**
- **K1**: **BOTH_RIGHT** (both G cards in positions 4–6) is untested.
- **K2**: **SPLIT** (one R in left, one in right) is untested.
- **K3**: **BOTH_RIGHT** (both B cards in positions 4–6) and **SPLIT** (specific configurations) are untested or inconsistent. 

**Conclusion:** Apply the confirmed rules for K1, K2, and K3 based on their branch (BOTH_LEFT, BOTH_RIGHT, or SPLIT). For untested cases, avoid assumptions and treat as unresolved.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G):** When the two G cards are **SPLIT** (one in positions 1–3, one in 4–6), swap positions **1 ↔ 3**.
- **K2 (R):** When the two R cards are **SPLIT**, swap positions **1 ↔ 3**.
- **K3 (B):** When the two B cards are in the **BOTH_RIGHT** (positions 4–6), swap positions **2 ↔ 4**.

**Applicability:**
- These rules are derived from the trajectory H12, where:
  - K1 (SPLIT) and K2 (SPLIT) both swapped positions 1 and 3.
  - K3 (BOTH_RIGHT) swapped positions 2 and 4.
- No evidence exists for other branches (e.g., K1/BOTH_LEFT, K3/SPLIT).

**Unresolved Cases:**
- Rules for K1/BOTH_LEFT, K1/BOTH_RIGHT, K3/SPLIT, and K3/BOTH_LEFT are untested and remain unknown.

**Observations from H12:**
- Pressing K2 (R) with SPLIT consistently swaps 1 ↔ 3.
- Pressing K3 (B) with BOTH_RIGHT swaps 2 ↔ 4.
- Pressing K1 (G) with SPLIT swaps 1 ↔ 3.

**Note:** The trajectory did not reach the goal, but individual steps align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G):**
  - **SPLIT:** When both G cards are in different halves, apply order `[3, 2, 1, 4, 5, 6]` (e.g., step 2 of H15).
  - **BOTH_RIGHT:** When both G cards are in positions 4–6, apply order `[1, 3, 4, 5, 6, 2]` (steps 5–6 of H15).
- **K2 (R):**
  - **BOTH_RIGHT:** When both R cards are in positions 4–6, apply order `[1, 6, 3, 4, 5, 2]` (step 3 of H15).
  - **SPLIT:** When R cards are in different halves, apply order `[3, 1, 2, 4, 5, 6]` (step 4 of H15).
- **K3 (B):**
  - **SPLIT:** When B cards are in different halves, apply order `[2, 3, 4, 5, 6, 1]` (step 1 of H15).

**Unresolved Cases:**
- **BOTH_LEFT** for any key (no observed examples in H15).
- **BOTH_LEFT** or **SPLIT** for K1/K2/K3 may have different rules in untested scenarios.

**Observations:**
- Trajectory H15 confirms the above rules for K1 (G), K2 (R), and K3 (B) under SPLIT and BOTH_RIGHT branches.
- The goal was not reached, but intermediate steps align with the derived rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill for Instance Q03

**Supported Rules:**

- **K2 (Red):**  
  - *When both red cards are in the right half (positions 4–6):* Swap the cards in **positions 2 and 6**.  
  - *Evidence:* Trajectory **H17, step 1** (initial queue: `["G80","G56","B34","R24","B70","R7"]` → after K2: `["G80","R7","B34","R24","B70","G56"]`). Positions 2 (G56) and 6 (R7) swapped.

- **K3 (Blue):**  
  - *When both blue cards are in the left half (positions 1–3):* Move the blue card in **position 3 to position 5**.  
    - *Evidence:* Trajectory **H17, step 4** (before: `["B34","R24","B70","G56","G80","R7"]` → after K3: `["B34","R24","G80","G56","B70","R7"]`). Blue card in position 3 (B70) moved to 5.  
  - *When blue cards are split (one in left, one in right):* Move each blue card **left by one position**. If moving left would go beyond position 1, move to **position 6**.  
    - *Evidence:*  
      - **H17, step 2:** Blue cards in positions 3 (B34) and 5 (B70) → moved to 2 and 4.  
      - **H17, step 5:** Blue card in position 1 (B34) → moved to 6 (invalid left move → position 6). Blue card in position 5 (B70) → moved to 4.

**Unresolved Cases:**  
- **K1 (Green):** No observations in the trajectory.  
- **K3 (Blue):** No evidence for the *BOTH_RIGHT* branch (both blue cards in positions 4–6).  

**Applicability:**  
Use these rules to manipulate the queue via K2 and K3. For K3, prioritize checking the branch (BOTH_LEFT/SPLIT) before applying the corresponding rearrangement.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill for Instance Q03

**Supported Rules:**
- **K1 (G) - SPLIT**: When both green cards are in positions 1–3 and 4–6, pressing K1 reverses the first three cards.  
  *Evidence*: In trajectory H19, the initial queue `[B24, R39, G59, R81, B38, G44]` became `[G59, R39, B24, R81, B38, G44]` after K1 (SPLIT), reversing positions 1–3 (`B24, R39, G59` → `G59, R39, B24`).  

- **K3 (B) - SPLIT**: When one blue card is in positions 1–3 and the other in 4–6, pressing K3 moves the left blue to position 2 and the right blue to position 4, shifting others accordingly.  
  *Evidence*: In H19, pressing K3 (SPLIT) on `[G59, R39, B24, R81, B38, G44]` resulted in `[R39, B24, R81, B38, G44, G59]` (B24 moved to position 2, B38 to position 4).  

- **K3 (B) - BOTH_LEFT**: When both blue cards are in positions 1–3, pressing K3 swaps the blue cards with the green cards in positions 3 and 5.  
  *Evidence*: In H19, pressing K3 (BOTH_LEFT) on `[B24, R81, B38, G44, G59, R39]` resulted in `[B24, R81, G59, G44, B38, R39]` (B38 and G59 swapped).  

**Unresolved Cases:**  
- No evidence for **K1 in BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2 (R)** behavior.  
- **K3 in BOTH_RIGHT** is untested.  

**Conclusion:** Use K1 to reverse the first three cards when green is split. Use K3 to move blue cards across halves or swap them when both are left. Avoid assumptions about unobserved branches.  
*Trajectory ID: H19*
</trajectory_skill>