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