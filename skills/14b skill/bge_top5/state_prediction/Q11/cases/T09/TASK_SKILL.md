<trajectory_skill id="H02">


### Skill for Instance Q11

**Supported Rules:**

1. **K2 (G inspection) with BOTH_RIGHT:**
   - *Action:* Rotate the entire queue left once (move the first card to the end).
   - *Evidence:* In trajectory H02, step 1: initial queue `[B81, B50, R51, G40, G35, R56]` → after pressing K2 (both G cards in positions 4 and 5), the queue becomes `[B50, R51, G40, G35, R56, B81]`. This matches a left rotation of the entire queue.

2. **K1 (R inspection) with SPLIT:**
   - *Action:* Unclear and inconsistent based on evidence. Two observed outcomes:
     - Step 2: Rotated the left half (positions 1-3) **right once**.
     - Step 3: Rotated the left half (positions 1-3) **left once**.
   - *Conclusion:* The rule for K1 with SPLIT cannot be determined definitively from the given trajectory. Further evidence is needed to resolve this ambiguity.

3. **K3 (B inspection) with SPLIT:**
   - *Action:* Unclear. In step 4, the before state was `[R51, G40, B50, G35, R56, B81]` (B cards at positions 3 and 6). After pressing K3, the queue became `[R51, B50, G35, R56, B81, G40]`. This suggests swapping the B card in the left half (position 3) with the G card in the right half (position 4), but this is speculative.

**Applicability:**
- Use **K2 with BOTH_RIGHT** to rotate the queue left once.
- Avoid assuming a fixed rule for **K1 with SPLIT** without further evidence.
- **K3 with SPLIT** requires additional testing to confirm its behavior.

**Unresolved Cases:**
- The rule for **K1 with SPLIT** remains ambiguous due to conflicting outcomes in trajectory H02 (steps 2 and 3).
- The exact behavior of **K3 with SPLIT** is not conclusively determined from the provided data.

**Trajectory Cited:** H02 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
### Skill for Instance Q11

**Supported Rules:**

- **K1 (R):**  
  - **BOTH_LEFT:** Swap positions 5 and 6.  
    *Observed in step 6 (before: ["G79","R22","R66","B37","B8","G2"] → after: ["G79","R22","R66","B8","G2","B37"]).*  
  - **SPLIT:** Swap position 1 with position 3.  
    *Observed in step 5 (before: ["R22","G2","G79","B37","B8","R66"] → after: ["G79","R22","G2","B37","B8","R66"]).*

- **K2 (G):**  
  - **BOTH_LEFT:** Move last card (position 6) to front; shift Gs right by 1.  
    *Observed in step 4 (before: ["G2","G79","B37","B8","R66","R22"] → after: ["R22","G2","G79","B37","B8","R66"]).*  
  - **SPLIT:** Move first card (position 1) to end; move left G (position 4) to 3, right G (position 6) to 5.  
    *Observed in step 1 (before: ["R66","B8","R22","G79","B37","G2"] → after: ["B8","R22","G79","B37","G2","R66"]).*

- **K3 (B):**  
  - **BOTH_LEFT:** Swap positions 1 and 4.  
    *Observed in step 3 (before: ["B8","G79","B37","G2","R66","R22"] → after: ["G2","G79","B37","B8","R66","R22"]).*  
  - **SPLIT:** Swap positions 2 and 6; move right B (position 4) to 3.  
    *Observed in step 2 (before: ["B8","R22","G79","B37","G2","R66"] → after: ["B8","G79","B37","G2","R66","R22"]).*

**Unresolved Cases:**  
No untested possibilities in this trajectory. All branches (BOTH_LEFT/SPLIT) for each key are confirmed by multiple steps in H09.  
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill for Instance Q11

**Supported Rules:**
- **K2 (G):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 6 and 2 ↔ 5 (observed in step 5: G cards in positions 1-2, leading to positions 1-2 swapping with 6-5).
  - **SPLIT**: Swap positions 4 ↔ 6 (observed in step 2: G cards in positions 3-5, leading to positions 4-6 swapping).

- **K3 (B):**
  - **BOTH_LEFT**: Swap positions 1 ↔ 4 (observed in step 4: B cards in positions 1-3, leading to position 1 swapping with 4).
  - **SPLIT**: Swap positions 3 ↔ 4 and 2 ↔ 6 (observed in step 3: B cards in positions 1-4, leading to positions 3-4 and 2-6 swapping).
  - **BOTH_RIGHT**: Swap positions 5 ↔ 6 (observed in step 6: B cards in positions 4-5, leading to position 5 swapping with 6).

**Unresolved Cases:**
- **K1 (R)**: Only one case (step 1) where both R cards were in the right half (positions 4-5). The observed result (R32 moved to position 2, R28 stayed in 4) suggests a possible rule, but insufficient data to confirm. No other cases of K1 are recorded in this trajectory.

**Applicability:**
- The rules for K2 and K3 are supported by multiple transitions in the trajectory. K1's behavior remains speculative due to limited data. Future steps should prioritize testing K1's rules in different branches (e.g., BOTH_LEFT, SPLIT) to confirm its behavior.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill for Instance Q11

**Supported Rules:**

1. **K1 (R color):**
   - **BOTH_LEFT (R cards in positions 1–3):** Swap positions 4 and 5.
     - *Observed in step 6: After pressing K1 on ["G30","R99","R39","B14","B6","G10"], positions 4 and 5 (B14, B6) are swapped.*
   - **SPLIT (R cards in both halves):** Move left R to position 2, right R to position 3, and shift position 3's card to position 1.
     - *Observed in step 2: Pressing K1 on ["R39","B6","G30","G10","B14","R99"] moves R39 (position 1) to position 2, R99 (position 6) to position 3, and G30 (position 3) to position 1.*
   - **BOTH_RIGHT (R cards in positions 4–6):** Swap positions 2 and 5.
     - *Observed in step 4: Pressing K1 on ["G30","B6","G10","B14","R99","R39"] swaps positions 2 (B6) and 5 (R99).*

2. **K2 (G color):**
   - **BOTH_LEFT (G cards in positions 1–3):** Swap positions 1 and 6, and positions 2 and 5.
     - *Observed in step 1: Pressing K2 on ["B6","G30","G10","B14","R99","R39"] swaps positions 1 (B6) and 6 (R39), and positions 2 (G30) and 5 (R99).*

3. **K3 (B color):**
   - **SPLIT (B cards in both halves):** Swap positions 2 and 3, and positions 5 and 6.
     - *Observed in step 3: Pressing K3 on ["G30","R39","B6","G10","B14","R99"] swaps positions 2 (R39) and 3 (B6), and positions 5 (B14) and 6 (R99).*
   - **BOTH_RIGHT (B cards in positions 4–6):** Swap positions 3 and 6.
     - *Observed in step 5: Pressing K3 on ["G30","R99","G10","B14","B6","R39"] swaps positions 3 (G10) and 6 (R39).*

**Unresolved Cases:**
- **K2 (G color):** No evidence for SPLIT or BOTH_RIGHT branches in this trajectory. These cases remain untested.
- **K3 (B color):** No evidence for BOTH_LEFT branch in this trajectory. Its behavior is unresolved.

**Applicability:**
- These rules apply to the observed transitions in trajectory **H14**. Unconfirmed branches (e.g., K2 SPLIT, K3 BOTH_LEFT) require further testing.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance Q11

**Supported Rules:**

1. **K3 (B) - BOTH_LEFT**:  
   When both blue cards are in positions 1–3, pressing K3 swaps **positions 1 and 4**.  
   - *Evidence*:  
     - Step 1: Initial queue `["G23","B4","B18","R21","R90","G43"]` → After K3: `["R21","B4","B18","G23","R90","G43"]` (positions 1 and 4 swapped).  
     - Step 4: Initial queue `["B4","B18","G23","R21","G43","R90"]` → After K3: `["R21","B18","G23","B4","G43","R90"]` (positions 1 and 4 swapped).  

2. **K2 (G) - SPLIT**:  
   When green cards are split (one in 1–3, one in 4–6), pressing K2 swaps **positions 4 and 6**.  
   - *Evidence*:  
     - Step 2: Initial queue `["R21","B4","B18","G23","R90","G43"]` → After K2: `["B4","B18","G23","R90","G43","R21"]` (positions 4 and 6 swapped).  
     - Step 3: Initial queue `["B4","B18","G23","R90","G43","R21"]` → After K2: `["B4","B18","G23","R21","G43","R90"]` (positions 4 and 6 swapped).  

**Unresolved Cases:**  
- **K2 (G) - BOTH_LEFT/BOTH_RIGHT**: No observed instances of G cards being both in 1–3 or both in 4–6.  
- **K1 (R)**: No actions involving K1 in this trajectory.  

**Note**: These rules apply only to the observed cases. Other scenarios (e.g., K2 with G in BOTH_LEFT or K1 actions) remain untested and require further data.
</trajectory_skill>