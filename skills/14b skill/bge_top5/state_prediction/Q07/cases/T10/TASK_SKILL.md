<trajectory_skill id="H01">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (B - Blue):**
   - **BOTH_LEFT (both B cards in positions 1–3):** Rearrange using source positions `[4, 1, 2, 3, 5, 6]` (e.g., step H01-1).
   - **SPLIT (one B in 1–3, one in 4–6):** Rearrange using `[1, 2, 4, 5, 6, 3]` (e.g., step H01-4).
   - **BOTH_RIGHT (both B in 4–6):** Rearrange using `[1, 4, 3, 2, 5, 6]` (e.g., step H01-5).

2. **K2 (R - Red):**
   - **BOTH_LEFT (both R in 1–3):** Rearrange using `[5, 2, 3, 4, 1, 6]` (e.g., steps H01-6, H01-8).
   - **BOTH_RIGHT (both R in 4–6):** Rearrange using `[1, 3, 4, 5, 6, 2]` (e.g., step H01-3).

3. **K3 (G - Green):**
   - **SPLIT (one G in 1–3, one in 4–6):** Rearrange using `[1, 2, 6, 4, 5, 3]` (e.g., step H01-2).
   - **BOTH_RIGHT (both G in 4–6):** No change observed (step H01-7), but this case remains unresolved.

**Unresolved Cases:**
- **K3 (G)** when both cards are in the left (BOTH_LEFT) or when both are in the right (BOTH_RIGHT) in other contexts. The latter (BOTH_RIGHT) shows no change in one instance, but this may not generalize.

**Applicability:**
- Use the above rules for the observed branches. For unresolved cases (e.g., K3-BOTH_RIGHT), avoid assumptions and treat as untested.

**Citations:**
- Trajectory H01: Steps 1–8 confirm the rules for K1 (BOTH_LEFT/SPLIT/BOTH_RIGHT), K2 (BOTH_LEFT/BOTH_RIGHT), and K3 (SPLIT). Step H01-7 highlights uncertainty for K3-BOTH_RIGHT.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Instance Q07

**Supported Rules:**

1. **K1 (B) - SPLIT:**  
   When both B cards are split (one in positions 1–3, one in 4–6), pressing K1 swaps the left B (position 3) with position 5 and the right B (position 6) with position 6 (no change).  
   - *Evidence:* Trajectory H03, step 1: B24 (pos 3) → pos 6; B8 (pos 6) → pos 5.  

2. **K3 (G) - BOTH_LEFT:**  
   When both G cards are in positions 1–3, pressing K3 moves the second G (pos 2) to position 6 and swaps the first G (pos 1) with the second G (pos 2).  
   - *Evidence:* Trajectory H03, step 2: G59 (pos 1) → pos 6; G79 (pos 2) → pos 1.  

3. **K2 (R) - BOTH_LEFT:**  
   When both R cards are in positions 1–3, pressing K2 swaps the first card (pos 1) with the fifth card (pos 5).  
   - *Evidence:* Trajectory H03, step 3: G79 (pos 1) → pos 5; B24 (pos 5) → pos 1.  

**Unresolved Cases:**  
- No evidence for K1/BOTH_LEFT, K1/BOTH_RIGHT, K2/BOTH_RIGHT, or K3/BOTH_RIGHT.  
- No data on how keys behave when their inspected color is not in the queue (though the problem states each color occurs twice).  

**Applicability:**  
These rules apply to the observed branches in H03. Other scenarios remain untested.
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Instance Q07

**Supported Rules:**

- **K1 (B):**
  - **SPLIT** (one B in positions 1-3, one in 4-6): Rotate positions 3 → 4 → 5 → 6 → 3 (observed in step 2 of H09).
  - **BOTH_RIGHT** (both B in 4-6): Swap positions 2 and 4 (observed in step 4 of H09).

- **K2 (R):**
  - **SPLIT** (one R in 1-3, one in 4-6): Move the R in the first half to position 2 and the R in the second half to position 5 (observed in steps 3 and 5 of H09).

- **K3 (G):**
  - **SPLIT** (one G in 1-3, one in 4-6): Swap positions 3 and 6 (observed in step 1 of H09).

**Applicability:**
- These rules apply to the specific branches (SPLIT, BOTH_LEFT, BOTH_RIGHT) based on the positions of the inspected color's cards.
- **Unresolved Cases:** No evidence for K1/BOTH_LEFT or K2/BOTH_LEFT rules in this trajectory. No K3/BOTH_LEFT or K3/BOTH_RIGHT scenarios observed.

**Evidence:**
- Trajectory H09 steps 1–5 confirm the above rules for K1 (B), K2 (R), and K3 (G) under SPLIT and BOTH_RIGHT conditions.
- Terminal reward of 1 in H09 validates successful application of these rules to reach the goal.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B):** When both B cards are in the left half (positions 1–3), **swap positions 1 and 4**.  
  *Evidence:* Trajectory H12, Step 1: `["B65","R50","B13","R62","G52","G56"]` → `["R62","B65","R50","B13","G52","G56"]`.

- **K2 (R):**  
  - When both R cards are in the left half (positions 1–3), **swap positions 1 and 5**.  
    *Evidence:* Trajectory H12, Step 3: `["R62","B65","R50","G52","G56","B13"]` → `["G56","B65","R50","G52","R62","B13"]`.  
  - When R cards are split (one in left, one in right), **move the left R to position 2 and the right R to position 5**.  
    *Evidence:* Trajectory H12, Steps 4–5:  
      - Step 4: `["G56","B65","R50","G52","R62","B13"]` → `["R62","G56","B65","R50","G52","B13"]`.  
      - Step 5: `["R62","G56","B65","R50","G52","B13"]` → `["G52","R62","G56","B65","R50","B13"]`.

- **K3 (G):** When both G cards are in the right half (positions 4–6), **move the fourth card to position 6, and the fifth and sixth cards to positions 4 and 5**.  
  *Evidence:* Trajectory H12, Step 2: `["R62","B65","R50","B13","G52","G56"]` → `["R62","B65","R50","G52","G56","B13"]`.

**Unresolved Cases:**  
- No evidence for K1 when B cards are split or both in the right.  
- No evidence for K3 when G cards are split or both in the left.  
- No evidence for K2 when both R cards are in the right.  

**Applicability:**  
Use the above rules for the observed branches (BOTH_LEFT, SPLIT, BOTH_RIGHT) and keys. Avoid assumptions about untested cases.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q07

**Supported Rules:**
- **K1 (B)**: When the two B cards are *SPLIT* (one in positions 1–3, one in 4–6), the rearrangement rule is `[1, 2, 4, 5, 6, 3]`.  
  - Observed in **H16** steps 1 and 4.  
- **K2 (R)**:  
  - **BOTH_LEFT** (both R cards in positions 1–3): Rule `[5, 2, 3, 4, 1, 6]` (observed in H16 step 2).  
  - **SPLIT** (R cards in positions 1–3 and 4–6): Rule `[5, 1, 2, 3, 4, 6]` (observed in H16 step 3).  

**Unresolved Cases:**  
- No evidence for **K1** with **BOTH_LEFT** or **BOTH_RIGHT**.  
- No evidence for **K2** with **BOTH_RIGHT**.  

**Observations:**  
- The trajectory confirms the rules for K1 (SPLIT) and K2 (BOTH_LEFT/SPLIT).  
- Failed to reach the goal within the budget, but individual steps align with the derived rules.  

**Action Plan:**  
Use the above rules for K1 and K2 in future tasks. Test unobserved branches (e.g., K1 with BOTH_LEFT) to refine the skill.
</trajectory_skill>