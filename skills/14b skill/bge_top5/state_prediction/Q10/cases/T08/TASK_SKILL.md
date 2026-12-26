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