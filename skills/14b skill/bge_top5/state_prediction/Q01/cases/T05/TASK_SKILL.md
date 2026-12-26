<trajectory_skill id="H03">


### Skill for Instance Q01

**Key Rules Identified:**

1. **K3 (G) - BOTH_LEFT**  
   - *Observation:* When both G cards are in positions 1–3, move the **leftmost G** to the end.  
   - *Evidence:* Trajectory H03, step 1: G16 (pos1) and G62 (pos2) → G62 stays in pos1, G16 moves to pos6.  
   - *Unresolved:* No other examples of K3's BOTH_LEFT case.

2. **K2 (B) - SPLIT**  
   - *Observation:* When B cards are split (one in 1–3, one in 4–6), **swap their positions**.  
   - *Evidence:* Trajectory H03, step 2: B59 (pos3) and B33 (pos5) → swapped to pos5 and pos3.  
   - *Unresolved:* Only one example; no confirmation of other SPLIT behaviors.

3. **K2 (B) - BOTH_RIGHT**  
   - *Observation:* When both B cards are in positions 4–6, move the **leftmost B in the right half** to the front.  
   - *Evidence:* Trajectory H03, step 4: B33 (pos4) and B59 (pos5) → B33 moves to pos1.  
   - *Unresolved:* Only one example; no confirmation of other BOTH_RIGHT behaviors.

4. **K1 (R) - SPLIT**  
   - *Observation:* When R cards are split (one in 1–3, one in 4–6), move the **right R to front** and the **left R to pos3**.  
   - *Evidence:* Trajectory H03, step 3: R9 (pos2) and R35 (pos4) → R35 to pos1, R9 to pos3.  
   - *Unresolved:* Only one example; cannot confirm this as an always rule.

**Unconfirmed Cases:**  
- K1's SPLIT rule is based on a single step.  
- No evidence for K1's BOTH_LEFT or BOTH_RIGHT cases.  
- No evidence for K3's SPLIT or BOTH_RIGHT cases.  

**Action Plan:**  
Apply the above rules for K3, K2, and K1 when their respective color pairs are in the observed branches. For untested cases (e.g., K1's SPLIT), proceed with caution and consider alternative explanations.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):** When both R cards are in the right half (`BOTH_RIGHT`), move the leftmost R (position 4) to the end.  
  *(Observed in step 2 of trajectory H05: R29 moved from position 4 to 6.)*

- **K2 (B):**  
  - If B cards are split (`SPLIT`), swap them.  
    *(Observed in step 1 of H05: B23 and B74 swapped between positions 3 and 5.)*  
  - If both B cards are in the left half (`BOTH_LEFT`), move the rightmost B (position 3) to the end.  
    *(Observed in step 4 of H05: B23 moved from position 3 to 6.)*

- **K3 (G):** When both G cards are in the left half (`BOTH_LEFT`), move the leftmost G (position 1) to the end.  
  *(Observed in step 3 of H05: G47 moved from position 1 to 6.)*

**Unresolved Cases:**  
- Effects of **K1** when R cards are split (`SPLIT`) or both in the left (`BOTH_LEFT`).  
- Effects of **K2** when B cards are both in the right half (`BOTH_RIGHT`).  
- Effects of **K3** when G cards are split (`SPLIT`).  

**Trajectory Evidence:**  
- **H05** confirms the rules for `K1`, `K2`, and `K3` in tested branches.  
- No conflicts observed in this trajectory.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**
  - **SPLIT**: Move the rightmost R to the front; shift the left R one position right (e.g., positions 3 and 4 → move R92 to front, R91 to position 4).
  - **BOTH_LEFT**: Swap the two R cards (e.g., positions 1 and 2 → swap R91 and R92).
- **K2 (B):**
  - **SPLIT**: Swap the two B cards (e.g., positions 2 and 5 → swap B38 and B67).
- **K3 (G):**
  - **BOTH_LEFT**: Move the leftmost G to the end (e.g., positions 1 and 3 → move G67 to position 6).

**Applicability:**
- These rules apply when the branch (BOTH_LEFT, SPLIT, or BOTH_RIGHT) matches the observed configuration of the inspected color’s cards in the queue.
- **K1** and **K2** rules are confirmed via trajectory H16. **K3**’s **BOTH_LEFT** rule is confirmed; other branches (e.g., SPLIT, BOTH_RIGHT) are untested.

**Unresolved Cases:**
- **K1** when both R cards are in the second half (BOTH_RIGHT).
- **K2** when both B cards are in the same half (BOTH_LEFT or BOTH_RIGHT).
- **K3** when the two G cards are split (SPLIT) or in the second half (BOTH_RIGHT).

**Evidence:**
- Trajectory H16 confirms the above rules through transitions like:
  - K3 (BOTH_LEFT): `["G67","B38","G43",...]` → `["B38","G43","R91",...]` (G67 moved to end).
  - K1 (SPLIT): `["B38","G43","R91","R92",...]` → `["R92","B38","G43","R91",...]` (R92 moved to front, R91 shifted right).
  - K2 (SPLIT): `["R92","B67","G43","R91","B38",...]` → `["R92","B38","G43","R91","B67",...]` (B67 and B38 swapped).

**Note:** Unconfirmed branches remain speculative. Use observed rules cautiously and test untested cases in future attempts.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R)**: When both R cards are in the **right half** (positions 4–6), **move the leftmost R card in the right half to the end**.  
  - *Evidence*: Step 2 (trajectory H18): R66 (pos 4) → end, R28 (pos 5) shifts left.  

- **K2 (B)**:  
  - When both B cards are in the **left half** (positions 1–3), **move the rightmost B card in the left half to the end**.  
    - *Evidence*: Step 3 (trajectory H18): B89 (pos 2) → end, others shift left.  
  - When B cards are **split** (one in left, one in right), **swap the two B cards**.  
    - *Evidence*: Step 4 (trajectory H18): B65 (pos 1) ↔ B89 (pos 6).  

- **K3 (G)**: When both G cards are **split** (one in left, one in right), **move the right G card to the end**.  
  - *Evidence*: Steps 1 and 5 (trajectory H18): G8 (pos 5/4) → end, others shift left.  

**Unresolved Cases:**  
- No evidence for K1 (R) in **BOTH_LEFT** or **SPLIT** scenarios.  
- No evidence for K3 (G) in **BOTH_LEFT** or **BOTH_RIGHT** scenarios.  

**Applicability:**  
Use the above rules for observed cases. Avoid assuming behavior for untested configurations (e.g., K1 with R cards split, K3 with G cards both in the left/right).  

**Trajectory Cited:** H18.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill for Instance Q01

**Supported Rules:**
- **K1 (R):**  
  - **BOTH_LEFT:** Swap the two R cards.  
    *(Observed in step 5: R43 and R47 in positions 1–3 → swapped to [R47, R43].)*  
  - **SPLIT:** Move the right R card to the front.  
    *(Observed in steps 3–4: R cards in positions 3–4 → R47 moved to front.)*  
  - **BOTH_RIGHT:** *Unresolved* (no evidence in this trajectory).  

- **K2 (B):**  
  - **BOTH_RIGHT:** Move the leftmost B in the right half to the front.  
    *(Observed in step 1: B90 (pos 4) moved to front.)*  
  - **SPLIT/BOTH_LEFT:** *Unresolved* (no evidence in this trajectory).  

- **K3 (G):**  
  - **SPLIT:** Move the right G card to the end.  
    *(Observed in step 2: G65 (pos 4) moved to end.)*  
  - **BOTH_RIGHT:** Swap the two G cards.  
    *(Observed in step 6: G42 and G65 swapped when both in positions 4–6.)*  
  - **BOTH_LEFT:** *Unresolved* (no evidence in this trajectory).  

**Unresolved Cases:**  
- K1’s action for **BOTH_RIGHT** (e.g., if both R cards are in positions 4–6).  
- K2’s actions for **SPLIT** or **BOTH_LEFT** (e.g., if B cards are split or both in 1–3).  
- K3’s action for **BOTH_LEFT** (e.g., if both G cards are in 1–3).  

**Trajectory Evidence:**  
- Trajectory H20 confirms rules for K1 (BOTH_LEFT/SPLIT), K2 (BOTH_RIGHT), and K3 (SPLIT/BOTH_RIGHT).  
- Failed episodes or other trajectories would be needed to resolve unresolved cases.  

**Applicability:**  
- Use the supported rules for the observed branches.  
- For unresolved cases, avoid assumptions and treat as unknown.
</trajectory_skill>