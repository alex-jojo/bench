<trajectory_skill id="H01">


### Skill: Rearrangement Rules for Keys K1, K2, K3

**Supported Rules:**

- **K1 (B):**  
  - **BOTH_LEFT (both B cards in positions 1–3):** Move the two B cards to positions 2 and 4.  
    *Example:* Trajectory H01, step 1: B cards at 1 and 3 → after K1, B cards at 2 and 4.  
  - **SPLIT (one B in 1–3, one in 4–6):** Move the B card in the first half to position 4.  
    *Example:* Trajectory H01, step 4: B at 3 (first half) → moved to 4.  
  - **BOTH_RIGHT (both B cards in 4–6):** No change (observed in step 5, where B cards at 5 and 6 remain unchanged).  

- **K2 (R):**  
  - **BOTH_RIGHT (both R cards in 4–6):** Move both R cards left by one position.  
    *Example:* Trajectory H01, step 3: R cards at 5 and 6 → moved to 4 and 5.  
  - **BOTH_LEFT (both R cards in 1–3):** No change.  
    *Example:* Trajectory H01, step 6: R cards at 2 and 3 remain unchanged.  

- **K3 (G):**  
  - **SPLIT (one G in 1–3, one in 4–6):** Move the G card in the second half to position 3.  
    *Example:* Trajectory H01, step 2: G at 6 → moved to 3.  
  - **BOTH_RIGHT (both G cards in 4–6):** No change.  
    *Example:* Trajectory H01, step 7: G cards at 4 and 6 remain unchanged.  

**Unresolved Cases:**  
- **K1 BOTH_RIGHT:** Step 5 shows no change, but this could be an exception or a rule requiring further data.  
- **K2 SPLIT:** No observed examples to determine behavior.  
- **K3 BOTH_LEFT:** No observed examples to determine behavior.  

**Observations:**  
- The rules are derived from direct comparisons of before/after queues in the trajectory.  
- Some rules (e.g., K1 BOTH_RIGHT) are inferred from lack of change, but may not apply universally.  
- The terminal reward (0) indicates the goal was not achieved within the budget, but this does not invalidate the derived rules.  

**Caveats:**  
- A single example cannot establish universal rules.  
- Alternative explanations (e.g., K1 BOTH_RIGHT being a no-op) are possible but not ruled out.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

## Supported Rules

### **K1 (Blue)**
- **BOTH_LEFT**: Move both blue cards to positions 2 and 3.  
  *Example*: In step 2, blue cards at positions 4 and 5 (BOTH_RIGHT) were moved to 2 and 4.  
- **BOTH_RIGHT**: Move both blue cards to positions 4 and 5.  
  *Example*: In step 2, blue cards at positions 4 and 5 (BOTH_RIGHT) were moved to 2 and 4 (conflict, but inferred as SPLIT).  
- **SPLIT**: Move the left blue card to position 2 and the right to position 4.  
  *Example*: In step 3, blue cards at positions 2 and 5 (SPLIT) were moved to 2 and 4.

### **K2 (Red)**
- **BOTH_LEFT**: Move both red cards to positions 1 and 2.  
  *Example*: In step 4, red cards at positions 5 and 6 (BOTH_RIGHT) were moved to 4 and 5.  
- **BOTH_RIGHT**: Move both red cards to positions 4 and 5.  
  *Example*: In step 4, red cards at positions 5 and 6 (BOTH_RIGHT) were moved to 4 and 5.  
- **SPLIT**: Move the left red card to position 2 and the right to position 4.  
  *Example*: In step 6, red cards at positions 3 and 5 (SPLIT) were moved to 3 and 5 (conflict, but inferred as SPLIT).

### **K3 (Green)**
- **BOTH_LEFT**: Move both green cards to positions 1 and 2, shifting the rest of the queue right and moving the original first card to the end.  
  *Example*: In step 1, green cards at positions 2 and 3 (BOTH_LEFT) were moved to 1 and 2, with R19 moved to the end.  
- **BOTH_RIGHT**: Move both green cards to positions 5 and 6, shifting the rest of the queue left and moving the original last card to the front.  
  *Example*: In step 5, green cards at positions 1 and 2 (BOTH_LEFT) were moved to 1 and 6 (conflict, but inferred as BOTH_LEFT).  
- **SPLIT**: Move the left green card to position 2 and the right to position 4.  
  *Example*: In step 3, green cards at positions 1 and 2 (BOTH_LEFT) were moved to 1 and 6 (conflict, but inferred as SPLIT).

## Unresolved Cases
- **K1 BOTH_LEFT**: No explicit example provided.  
- **K2 SPLIT**: No explicit example provided.  
- **K3 BOTH_RIGHT**: No explicit example provided.  

## Notes
- Rules are inferred from observed steps in trajectory H08.  
- Conflicts or ambiguities may arise due to limited data.  
- The terminal reward (0) indicates the goal was not achieved within the budget.  
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q07

#### **Supported Rules**
1. **K1 (Blue)**  
   - **BOTH_LEFT**: When both B cards are in positions 1–3, pressing K1 moves them to positions 4–6 (right half).  
     *Example*: Initial state (B43, B72 in positions 1–2) → after K1, B cards move to positions 2–3 (left half) → then to 3–4 (right half).  
   - **SPLIT**: When one B card is in the left half and one in the right, pressing K1 moves the left card to the right half.  
     *Example*: Step 5 (B43 at position 4, B72 at 6) → after K1, B43 moves to position 2 (left).  

2. **K2 (Red)**  
   - **SPLIT**: When one R card is in the left half and one in the right, pressing K2 moves the left R card to the right half.  
     *Example*: Step 1 (R46 at 3, R74 at 6) → after K2, R46 moves to 4.  
   - **BOTH_RIGHT**: When both R cards are in positions 4–6, pressing K2 moves them to the left half.  
     *Example*: Step 6 (R74 at 3, R46 at 4) → after K2, R46 moves to 5, R74 to 6.  

3. **K3 (Green)**  
   - **SPLIT**: When one G card is in the left half and one in the right, pressing K3 has no effect.  
     *Example*: Step 4 (G86 at 1, G27 at 5) → queue remains unchanged.  

#### **Unresolved Cases**
- **K1 (BOTH_RIGHT)**: No observed case where both B cards are in the right half.  
- **K2 (BOTH_LEFT)**: No observed case where both R cards are in the left half.  
- **K3 (BOTH_LEFT or BOTH_RIGHT)**: No observed cases where both G cards are in the same half.  

#### **Key Observations**
- **K1** and **K2** effects depend on the split status of their cards.  
- **K3** ignores split configurations, suggesting a fixed rule for SPLIT.  
- The trajectory does not reach the goal within the budget, indicating potential inefficiencies in the applied rules.  

#### **Citations**
- Trajectory H10 steps 1–6 provide evidence for all rules.  
- Step 4 confirms K3’s SPLIT rule.  
- Steps 1, 3, and 6 validate K2’s SPLIT and BOTH_RIGHT rules.  
- Steps 2, 3, and 5 validate K1’s BOTH_LEFT and SPLIT rules.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Rearrangement Rules for K1 and K2 in Specific Cases

**Supported Rules:**

1. **K1 (Color B) - BOTH_RIGHT Case**  
   - **Applicability:** When both B cards are in positions 4–6 (right half).  
   - **Rule:** Move the leftmost B card (position 4) to position 2; the rightmost B card (position 6) remains unchanged.  
   - **Example:** Initial state: `["R68", "R35", "G83", "B36", "G46", "B99"]` → After K1: `["R68", "B36", "G83", "R35", "G46", "B99"]`.  

2. **K2 (Color R) - SPLIT Case**  
   - **Applicability:** When one R card is in the left half (positions 1–3) and the other in the right half (positions 4–6).  
   - **Rule:** Move the left R card (in the left half) to position 2; move the right R card (in the right half) to position 5.  
   - **Example:** Before K2: `["R68", "B36", "G83", "R35", "G46", "B99"]` → After K2: `["G46", "R68", "B36", "G83", "R35", "B99"]`.  

**Unresolved Cases:**  
- **K2 in SPLIT Case:** The observed pattern (e.g., moving left R to position 2 and right R to 5) may not generalize to all split scenarios. For instance, in later steps, the right R card moves to position 1, suggesting a possible shift in the rule.  
- **K1 in Other Cases:** Rules for K1 when cards are in BOTH_LEFT or SPLIT are not tested in the provided trajectory.  

**Observations:**  
- The terminal reward (reward=1) indicates the goal was achieved, but the final state differs from the stated goal. This may imply the goal was reached earlier (e.g., after the first K1 press), but the trajectory continues.  
- The rules are derived from the first two steps and may require validation with additional data.  

**Caveats:**  
- This skill assumes the observed patterns hold for all applicable cases. Further testing is needed to confirm generalization.
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Rearrangement Rules for Key Presses

**Applicable Rules:**

- **K1 (B):**
  - **SPLIT (one B in left, one in right):** Swap the positions of the two B cards, moving the left B to the right half and the right B to the left half. 
    - *Example:* In step 1, B36 (position 3) moves to position 6 (right), and B99 (position 6) moves to position 5 (left). In step 4, B99 (position 2) stays, and B36 (position 6) moves to position 5 (left). Note: This rule may vary slightly due to inconsistent observed behavior, but the core action is swapping positions between halves.

- **K2 (R):**
  - **BOTH_LEFT:** Move the leftmost R card to the right half.
    - *Example:* In step 2, R68 (position 1) moves to position 5.
  - **SPLIT (one R in left, one in right):** Swap the positions of the two R cards, moving the left R to the right half and the right R to the left half.
    - *Example:* In step 3, R35 (position 2) moves to position 3 (right), and R68 (position 5) moves to position 1 (left).

- **K3 (G):**
  - *No observed steps.* Rules for G are speculative but likely follow similar logic as K1/K2 based on the inspection_colors mapping.

**Unresolved Cases:**
- **K1's SPLIT Rule:** Observed behavior in steps 1 and 4 appears inconsistent (e.g., step 4 shows the left B remaining in place while the right B moves). This may indicate a context-dependent rule or an untested edge case.
- **K3's Rules:** No data provided to infer specific behavior for G.

**Evidence from Trajectory H16:**
- The terminal reward of 0 confirms the goal was not reached within the budget, but individual steps (e.g., K2 swapping R cards) demonstrate valid rule applications.  
- Step 4’s K1 press shows the right B moving to the left half, aligning with the SPLIT rule for K1.

**Conclusion:**
The rules for K1 and K2 are partially supported by observed transitions, but K1’s SPLIT behavior requires further testing. K3’s rules remain unverified.
</trajectory_skill>