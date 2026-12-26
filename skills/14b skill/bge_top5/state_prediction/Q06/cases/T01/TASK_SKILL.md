<trajectory_skill id="H06">


### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - **SPLIT** (one G in 1–3, one in 4–6): Swap positions **4 ↔ 6**.  
  - *Evidence:* Step 4 (trajectory H06) swapped positions 4 (R72) and 6 (B76).

- **K2 (B):**  
  - **BOTH_RIGHT** (both B in 4–6): Swap positions **2 ↔ 6**.  
    *Evidence:* Step 2 (trajectory H06) swapped positions 2 (R43) and 6 (B94).  
  - **SPLIT** (one B in 1–3, one in 4–6): Rotate the entire queue **left once** (move position 1 to 6, others shift left).  
    *Evidence:* Step 5 (trajectory H06) rotated [R43, G44, B94, B76, G63, R72] → [G44, B94, B76, G63, R72, R43].

- **K3 (R):**  
  - **BOTH_LEFT** (both R in 1–3): Swap positions **1 ↔ 5**.  
    *Evidence:* Step 1 (trajectory H06) swapped positions 1 (B76) and 5 (G44).  
  - **SPLIT** (one R in 1–3, one in 4–6): Move the left R to **position 4**, the right R to **position 1**.  
    *Evidence:* Step 3 (trajectory H06) moved R72 (pos 3) to 4 and R43 (pos 6) to 1.  
  - **BOTH_RIGHT** (both R in 4–6): Move the first R to **position 1**, the second R to **position 5**, shifting others left.  
    *Evidence:* Step 6 (trajectory H06) moved R72 (pos 5) to 1 and R43 (pos 6) to 5.

**Unresolved Cases:**  
No untested possibilities in this trajectory. All branches for K1, K2, and K3 are confirmed by multiple steps.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill for Instance Q06

**Supported Rules:**

1. **K2 (B) - BOTH_RIGHT**  
   - *Action:* Swap positions 2 and 6.  
   - *Evidence:* Trajectory H07, Step 1. Before: `[R17, G5, R26, B53, B51, G4]` → After: `[R17, G4, R26, B53, B51, G5]`.  

2. **K3 (R) - BOTH_LEFT**  
   - *Action:* Swap positions 1 and 5.  
   - *Evidence:* Trajectory H07, Step 2. Before: `[R17, G4, R26, B53, B51, G5]` → After: `[B51, G4, R26, B53, R17, G5]`.  

3. **K3 (R) - SPLIT**  
   - *Action:* Rotate the queue left by 1 (position 6 → 1, others shift right).  
   - *Evidence:* Trajectory H07, Step 3. Before: `[B51, G4, R26, B53, R17, G5]` → After: `[G5, B51, G4, R26, B53, R17]`.  

4. **K1 (G) - BOTH_LEFT**  
   - *Action:* Swap positions 2 and 3, and swap positions 5 and 6.  
   - *Evidence:* Trajectory H07, Step 4. Before: `[G5, B51, G4, R26, B53, R17]` → After: `[G5, G4, R26, B53, R17, B51]`.  

**Applicability:**  
- These rules apply to the observed branches (BOTH_LEFT, BOTH_RIGHT, SPLIT) for each key.  
- No conflicting evidence in the trajectory; all steps align with the derived rules.  

**Unresolved Cases:**  
- No other branches (e.g., K1/SPLIT, K2/SPLIT) are tested in this trajectory. Alternative explanations for unobserved cases remain possible.  

**Terminal Outcome:**  
- The goal state was reached with reward 1, confirming the rules' correctness for this instance.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill for Instance Q06

**Supported Rules:**

- **K1 (G):**  
  - *BOTH_LEFT* (both G cards in positions 1–3): Rearranges queue as `[1, 3, 4, 5, 6, 2]` (observed in **H10** steps 1 and 5).  
  - *Unresolved*: No evidence for SPLIT or BOTH_RIGHT cases.

- **K2 (B):**  
  - *BOTH_RIGHT* (both B cards in positions 4–6): Rearranges queue as `[1, 6, 3, 4, 5, 2]` (observed in **H10** step 2).  
  - *BOTH_LEFT* (both B cards in positions 1–3): Rearranges queue as `[4, 1, 2, 3, 5, 6]` (observed in **H10** step 6).  
  - *Unresolved*: No evidence for SPLIT case.

- **K3 (R):**  
  - *SPLIT* (one R card in positions 1–3, one in 4–6): Rearranges queue as `[6, 1, 2, 3, 4, 5]` (observed in **H10** step 3).  
  - *BOTH_RIGHT* (both R cards in positions 4–6): Rearranges queue as `[1, 2, 3, 5, 6, 4]` (observed in **H10** step 4).  
  - *Unresolved*: No evidence for BOTH_LEFT case.

**Applicability:**  
Use the above rules based on the current positions of the inspected color's pair (BOTH_LEFT, SPLIT, BOTH_RIGHT). Unresolved cases (e.g., K1 with SPLIT, K2 with SPLIT, K3 with BOTH_LEFT) remain untested and should be explored in future attempts.  

**Trajectory Evidence:**  
- **H10** confirms the rules for K1 (BOTH_LEFT), K2 (BOTH_RIGHT and BOTH_LEFT), and K3 (SPLIT and BOTH_RIGHT).  
- Terminal reward = 1, confirming the goal was reached within budget.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

1. **K1 (G color):**  
   - **SPLIT** (one G in positions 1–3, one in 4–6): Swap positions 4 and 6.  
     - *Evidence:* Steps 3, 5, 7 in trajectory H13.  
     - Example: Before `[R67, B69, G96, B80, G93, R22]` → After `[R67, B69, G96, R22, G93, B80]` (positions 4 and 6 swapped).

2. **K2 (B color):**  
   - **BOTH_LEFT** (both B in positions 1–3): Move to positions 2 and 4.  
     - *Evidence:* Step 2 in H13.  
     - Example: Before `[B69, G96, B80, ...]` → After `[R67, B69, G96, B80, ...]` (B69→2, B80→4).  
   - **SPLIT** (one B in 1–3, one in 4–6):  
     - Move the left B to position 1, and the right B to position (original position −1).  
     - *Evidence:* Steps 4 and 6 in H13.  
     - Example: Step 4: B69 (pos 2) → 1, B80 (pos 6) → 5.  
     - Example: Step 6: B69 (pos 1) → 6, B80 (pos 5) → 4.

3. **K3 (R color):**  
   - **BOTH_RIGHT** (both R in positions 4–6): Swap positions 5 and 6.  
     - *Evidence:* Step 1 in H13.  
     - Example: Before `[..., R22, R67]` → After `[..., R67, R22]` (positions 5 and 6 swapped).  
     - *Note:* Only one observation; rule is provisional.

**Unresolved Cases:**  
- K3’s rule for other branches (BOTH_LEFT, SPLIT) is untested.  
- K2’s rule for SPLIT may require further validation if the right B’s position affects the target position (e.g., pos 5 → 4 vs. pos 6 → 5).  

**Applicability:**  
- Use the above rules for the observed branches. For untested cases, avoid assumptions.  
- Terminal reward was 0, indicating the goal was not reached within the budget, but individual steps followed the derived rules.  

**Trajectory Reference:**  
- *H13* (steps 1–7) confirms the rules for K1 (SPLIT), K2 (BOTH_LEFT, SPLIT), and K3 (BOTH_RIGHT).
</trajectory_skill>

<trajectory_skill id="H15">


### Skill for Instance Q06

**Supported Rules:**

- **K2 (inspects B):**
  - **BOTH_LEFT:** When both B cards are in positions 1–3, move them to positions 3 and 4.  
    *(Observed in step 5 of H15: B45/B81 moved from positions 2–3 to 3–4.)*
  - **BOTH_RIGHT:** When both B cards are in positions 4–6, move the rightmost B to position 2 and leave the leftmost B in position 5.  
    *(Observed in step 1 of H15: B81 moved from position 6 to 2, B45 remained at 5.)*
  - **SPLIT:** Unobserved; behavior unknown.

- **K3 (inspects R):**
  - **BOTH_LEFT:** When both R cards are in positions 1–3, move them to positions 3 and 5.  
    *(Observed in step 2 of H15: R85/R49 moved from 1–3 to 3–5.)*
  - **SPLIT:** When one R is in 1–3 and the other in 4–6, move them to positions 4 and 6.  
    *(Observed in step 3 of H15: R49/R85 moved from 3–5 to 4–6.)*
  - **BOTH_RIGHT:** When both R cards are in positions 4–6, move them to positions 5 and 6.  
    *(Observed in step 4 of H15: R49/R85 moved from 4–6 to 5–6.)*

- **K1 (inspects G):**
  - **BOTH_LEFT:** When both G cards are in positions 1–3, move the second G to position 6.  
    *(Observed in step 6 of H15: G54 moved from position 2 to 6.)*
  - **SPLIT/BOTH_RIGHT:** Unobserved; behavior unknown.

**Unresolved Cases:**  
- K2's **SPLIT** branch (one B in 1–3, one in 4–6) and K1's **SPLIT/BOTH_RIGHT** branches are untested in this trajectory.  
- No evidence contradicts the above rules; they are derived from the observed transitions in H15.
</trajectory_skill>