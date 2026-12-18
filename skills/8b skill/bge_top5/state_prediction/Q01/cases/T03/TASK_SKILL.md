<trajectory_skill id="H03">


### Skill: Rearrangement Rules for Key Presses in Instance Q01

**Supported Rules:**
- **K3 (Green):**  
  - **BOTH_LEFT (cards in positions 1-3):** Swap the two Green cards.  
    *Example:* Trajectory H03, Step 1: ["G16", "G62", ...] → ["G62", "G16", ...] (swapped).  
  - **BOTH_RIGHT (cards in positions 4-6):** Move the left card to the front (position 1).  
    *Untested case; no evidence in provided data.*  

- **K2 (Blue):**  
  - **SPLIT (cards in positions 1-3 and 4-6):** Swap the two Blue cards.  
    *Example:* Trajectory H03, Step 2: ["B59", "B33", ...] → ["B33", "B59", ...] (swapped).  
  - **BOTH_RIGHT (cards in positions 4-6):** Move the left card to the front (position 1).  
    *Example:* Trajectory H03, Step 4: ["B33", "B59", ...] → ["B33", ...] (moved B33 to front).  

- **K1 (Red):**  
  - **SPLIT (cards in positions 1-3 and 4-6):** Move the left card to the front (position 1), and the right card to position 3.  
    *Example:* Trajectory H03, Step 3: ["R9", "R35", ...] → ["R35", "R9", ...] (R35 moved to front, R9 to position 3).  
  - **Unresolved Cases:**  
    - **BOTH_LEFT or BOTH_RIGHT:** No evidence provided to confirm rules.  

**Untested Possibilities:**  
- **K3's BOTH_RIGHT:** No observed case to validate moving left card to front.  
- **K1's BOTH_LEFT/BOTH_RIGHT:** No data to determine actions.  

**Evidence Rules Out:**  
- **K1's SPLIT:** Swapping cards is inconsistent with observed results.  
- **K2's BOTH_LEFT:** No evidence of swapping in this scenario.  

**Conclusion:**  
Rules for K3 (BOTH_RIGHT) and K1 (BOTH_LEFT/BOTH_RIGHT) remain unresolved. The provided trajectory supports swapping for SPLIT cases (K2, K3) and moving left cards to front for BOTH_RIGHT (K2). Further testing is required for other cases.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
# Skill: Rearrangement Rules for Key Presses

## Supported Rules
- **K1 (R):**  
  - **Split (one in left half, one in right half):** Swap the two R cards.  
  - **Both in same half:** Move the rightmost R card to the end of the queue.  

- **K2 (B):**  
  - **Split (one in left half, one in right half):** Swap the two B cards.  
  - **Both in same half:** Move the rightmost B card to the end of the queue.  

- **K3 (G):**  
  - **Both in same half:** Move the leftmost G card to the end of the queue.  
  - **Split:** No observed case; rule not tested.  

## Applicability
- Rules are applied based on the initial positions of the two cards of the inspected color.  
- **Split** is determined by whether cards are in positions 1–3 (left) or 4–6 (right).  

## Unresolved Cases
- **K3 (G) when split:** No evidence from the trajectory to confirm behavior.  
- **K1/K2 when both in same half but not adjacent:** Untested scenarios (e.g., both in left half but not positions 1–2).  

## Evidence
- **Trajectory H05:**  
  - K1 swaps R cards when split (Step 2).  
  - K2 swaps B cards when split (Step 1) and moves right B to end when both in left half (Step 4).  
  - K3 moves left G to end when both in left half (Step 3).  
- **Terminal Reward:** Goal achieved within budget, confirming rule consistency.  
```
</trajectory_skill>

<trajectory_skill id="H10">


```markdown
# Skill: Rearrangement Rules for Keys K1, K2, K3 in Instance Q01

## Supported Rules
- **K1 (R)**
  - **SPLIT**: Move the right R card to the left end.
    - *Example*: Trajectory H10, Step 2: Pressing K1 when R cards are at positions 1 and 4 moves R49 (right R) to position 1.
  - **BOTH_LEFT**: No change.
    - *Example*: Trajectory H10, Step 5: Pressing K1 when R cards are at positions 2 and 3 leaves the queue unchanged.

- **K2 (B)**
  - **SPLIT**: Swap the two B cards.
    - *Example*: Trajectory H10, Step 1: Pressing K2 when B cards are at positions 3 and 6 swaps B75 and B32.
  - **BOTH_RIGHT**: No change.
    - *Example*: Trajectory H10, Step 4: Pressing K2 when B cards are at positions 4 and 6 leaves the queue unchanged.

- **K3 (G)**
  - **BOTH_RIGHT**: No change.
    - *Example*: Trajectory H10, Step 4: Pressing K3 when G cards are at positions 4 and 5 leaves the queue unchanged.

## Unresolved Cases
- **K2 (B) in SPLIT**: In Trajectory H10, Step 3, pressing K2 when B cards are at positions 4 and 6 results in B32 moving to position 1, which does not align with the "swap" rule. This suggests a potential inconsistency or an alternative rule (e.g., moving the left B to the left end) not yet validated by other steps. Further evidence is needed to confirm the exact behavior.

## Observations
- The terminal reward is 0, indicating the goal state was not reached within the budget. The steps show partial progress but no complete rearrangement to match the goal.
- The rules for K1 and K3 are consistent across observed cases, while K2's behavior in SPLIT cases requires further analysis.
```
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Rearrangement Rules for Keys K1, K2, K3  

**Supported Rules:**  
- **K1 (R):**  
  - *BOTH_LEFT or BOTH_RIGHT:* Move the **leftmost R** card to the end of the queue.  
  - *SPLIT:* Do nothing (queue remains unchanged).  
  - *Unresolved:* Behavior for **split** cases where R cards are in different halves (e.g., one in left, one in right) is untested.  

- **K2 (B):**  
  - *BOTH_LEFT:* Move the **rightmost B** card to the end of the queue.  
  - *SPLIT:* Swap the two B cards.  
  - *Unresolved:* Behavior for **BOTH_RIGHT** or other split configurations is untested.  

- **K3 (G):**  
  - *BOTH_LEFT:* Move the **leftmost G** card to the end of the queue.  
  - *SPLIT:* Move the **rightmost G** card to the end of the queue.  
  - *BOTH_RIGHT:* Move the **rightmost G** card to the end of the queue.  
  - *Unresolved:* Behavior for **split** cases where G cards are in different halves (e.g., one in left, one in right) is untested.  

**Evidence from Trajectory H19:**  
- **K1** (R):  
  - **BOTH_RIGHT** (initial positions 4 and 6): Moved left R (R39) to end.  
  - **SPLIT** (positions 1 and 4): Queue unchanged.  
- **K2** (B):  
  - **BOTH_LEFT** (positions 2 and 3): Moved right B (B36) to end.  
  - **SPLIT** (positions 3 and 5): Swapped B cards.  
- **K3** (G):  
  - **BOTH_LEFT** (positions 1 and 2): Moved left G (G45) to end.  
  - **SPLIT** (positions 1 and 5): Moved right G (G45) to end.  

**Unresolved Cases:**  
- K1’s behavior for **split** configurations (e.g., R cards in left and right halves) is untested.  
- K2’s behavior for **BOTH_RIGHT** or other split scenarios is untested.  
- K3’s behavior for **split** configurations (e.g., G cards in left and right halves) is untested.  

**Conclusion:**  
The rules are consistent with the observed steps in H19. However, additional testing is required to confirm behavior in untested cases.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Rearrangement Rules for Key Presses

**Supported Rules:**
- **K1 (R):**
  - **BOTH_LEFT**: Swap the two R cards.
    - *Example*: Trajectory H20, step 5: R47 (pos 1) and R43 (pos 2) swapped to [R43, R47, ...].
  - **SPLIT**: Move the rightmost R card to the front.
    - *Example*: Trajectory H20, step 3: R47 (pos 4) moved to front; step 4: R43 (pos 4) moved to front.
  - **BOTH_RIGHT**: Untested. No observed case in the trajectory.

- **K2 (B):**
  - **BOTH_RIGHT**: Move the leftmost B card to the front.
    - *Example*: Trajectory H20, step 1: B90 (pos 4) moved to front.
  - **SPLIT**: Untested. No observed case in the trajectory.

- **K3 (G):**
  - **SPLIT**: Move the rightmost G card to the end.
    - *Example*: Trajectory H20, step 2: G65 (pos 4) moved to end.
  - **BOTH_RIGHT**: Swap the two G cards.
    - *Example*: Trajectory H20, step 6: G42 (pos 4) and G65 (pos 6) swapped to [G65, G42, ...].

**Unresolved Cases:**
- **K1 (R) in BOTH_RIGHT**: No observed example in the trajectory. Could involve moving or swapping.
- **K2 (B) in SPLIT**: No observed example. Could involve moving or swapping.
- **K3 (G) in BOTH_LEFT**: No observed example. Could involve moving or swapping.

**Observations:**
- The rules for **K1 (R)** and **K3 (G)** in split cases involve moving the rightmost card to the front or end, respectively. 
- **K2 (B)** in **BOTH_RIGHT** consistently moves the leftmost card to the front. 
- **K3 (G)** in **BOTH_RIGHT** swaps the two cards, while **K1 (R)** in **BOTH_LEFT** swaps them. 

**Note:** This skill is based on the provided trajectory and does not account for untested scenarios.
</trajectory_skill>