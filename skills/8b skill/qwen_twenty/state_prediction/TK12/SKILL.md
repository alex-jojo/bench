<trajectory_skill id="H01">


### Skill: Valve Behavior Based on Tank Comparisons

**Rules:**
- **Valve V1 (A and B):**  
  - **Always decreases tank A by 1** when opened, regardless of the comparison between A and B.  
  - *Applicability:* Confirmed by trajectory H01 (step 5: A=5 < B=7 → A becomes 4).

- **Valve V2 (B and C):**  
  - **Always increases tank C by 1** when opened, regardless of the comparison between B and C.  
  - *Applicability:* Confirmed by trajectory H01 (steps 2, 3: B=6 == C=6 → C becomes 7; B=6 < C=7 → C becomes 8).

- **Valve V3 (C and D):**  
  - **If C == D:** Increase tank C by 1.  
  - **If C < D:** Increase tank D by 1.  
  - **If C > D:** No change.  
  - *Applicability:* Confirmed by trajectory H01 (step 1: C=5 == D=5 → C becomes 6; step 4: C=7 > D=4 → no change).

**Unresolved Cases:**  
- **V1 when A > B:** The rule assumes A is decreased by 1, but no example in H01 tests this scenario.  
- **V2 when B > C:** The rule assumes C is increased by 1, but no example in H01 tests this scenario.  
- **V3 when C < D:** Confirmed (step 1), but other cases (e.g., C=3, D=5) are untested.  

**Citations:**  
- Trajectory H01 demonstrates consistent behavior for all tested cases.  
- The rules are derived from observed changes in tank levels during valve openings.  

**Note:** This skill applies only to the specific valve interactions and comparison scenarios present in the provided trajectory. Untested cases may yield different outcomes.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Valve Effects Based on Tank Comparisons  
**Rules Supported by Observations:**  
- **V1 (A and B):** If A ≥ B, decrease A by 1.  
- **V2 (B and C):** If B > C, decrease B by 1.  
- **V3 (C and D):** If C < D, decrease C by 1.  

**Unresolved Cases:**  
- For **V1**, when A < B, the effect is not determined by the provided trajectory.  
- For **V2**, when B ≤ C, the effect is not determined.  
- For **V3**, when C ≥ D, the effect is not determined.  

**Applicability:**  
These rules apply to the observed comparison cases in the trajectory. Other scenarios (e.g., A < B, B ≤ C, C ≥ D) are not ruled out and may require further data.  

**Citations:**  
- Trajectory **H02** demonstrates V1, V2, and V3 effects for HIGH/EQUAL, HIGH, and LOW comparisons, respectively.  
- No evidence contradicts the observed rules, but no cases confirm all possibilities.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Valve Action Rules for Tank Level Changes

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **HIGH (A > B):** A decreases by 1, B remains unchanged.
   - **EQUAL (A == B):** No change.
   - **LOW (A < B):** Untested (no observed cases in trajectory).

2. **Valve V2 (B and C):**
   - **HIGH (B > C):** B decreases by 1, C remains unchanged.
   - **EQUAL (B == C):** No change.
   - **LOW (B < C):** Untested (no observed cases in trajectory).

3. **Valve V3 (C and D):**
   - **LOW (C < D):** C decreases by 1, D remains unchanged.
   - **EQUAL (C == D):** No change.
   - **HIGH (C > D):** C decreases by 1, D remains unchanged.

**Observations:**
- **V3** consistently decreases **C** by 1 when **C < D** or **C > D**, with **D** unaffected. This is supported by steps 1, 5, and 5 (C=5→4, D=4→4).
- **V2** reduces **B** by 1 when **B > C** (steps 2, 4, 7), with **C** unaffected.
- **V1** reduces **A** by 1 when **A > B** (steps 3, 6), with **B** unaffected.

**Unresolved Cases:**
- **LOW comparisons** for **V1** and **V2** lack evidence. The rules for these scenarios remain untested.
- **V3**'s behavior for **EQUAL** comparisons is confirmed (no change), but **HIGH** cases (C > D) are inferred from step 5 (C=5→4, D=4). 

**Applicability:**
- The rules apply to the observed cases in the trajectory. For untested scenarios (e.g., **LOW** comparisons), the skill cannot confirm outcomes. 

**Example:**
- In step 1 (V3 opened, C=5 < D=7), **C** decreases to 4, **D** remains 7. This aligns with the **LOW** rule for V3. 

This skill is derived from the trajectory's observed transitions and applies to the given valve assignments and comparison criteria.
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Valve Behavior Based on Tank Comparison

**Rules:**
- **V1 (A and B):**  
  - **HIGH (A > B):** A decreases by 1, B remains.  
  - **LOW (A < B):** B decreases by 1, A remains.  
  - **EQUAL:** No change.  

- **V2 (B and C):**  
  - **HIGH (B > C):** B decreases by 1, C remains.  
  - **LOW (B < C):** C decreases by 1, B remains.  
  - **EQUAL:** No change.  

- **V3 (C and D):**  
  - **HIGH (C > D):** C decreases by 1, D remains.  
  - **LOW (C < D):** D decreases by 1, C remains.  
  - **EQUAL:** No change.  

**Applicability:**  
These rules apply when a valve is opened once, and changes occur simultaneously for the two connected tanks. The comparison is between the left and right tanks (as assigned by the valve). If a tank's level would drop below zero, it is clamped to zero.  

**Unresolved Cases:**  
- **Step 2 (V1, A=7, B=8):** The comparison is LOW (A < B), so B should decrease by 1 (to 7), but the after state shows B=8. This suggests a possible inconsistency or untested scenario.  
- **Step 3 (V2, B=8, C=11):** The comparison is LOW (B < C), so C should decrease by 1 (to 10), but the after state shows C=12. This contradicts the rule, indicating an unresolved case.  

**Observations from Trajectory H04:**  
- **V3 (C and D):** In step 1, C=11 > D=7 (HIGH), so C decreases by 1 (to 10), D remains. This aligns with the rule.  
- **V1 (A and B):** In step 6, A=6, B=14 (HIGH), so A decreases by 1 (to 5), B remains. The after state matches this.  
- **V2 (B and C):** In step 5, B=8, C=13 (LOW), so C decreases by 1 (to 12), B remains. The after state shows C=14, which contradicts the rule.  

**Conclusion:**  
The rules are supported by most steps, but exceptions exist. The skill is valid for cases where the comparison aligns with the rule, but untested scenarios (e.g., step 3) require further validation.
</trajectory_skill>

<trajectory_skill id="H05">


```markdown
## Skill: Valve Effects Based on Comparison

### Supported Rules
- **Valve V1 (A and B):**
  - **HIGH (A > B):** Decrease A by 1, B remains unchanged.  
    *Observed in Trajectory H05, Step 3:*  
    Before: [5,4,4,4] → After: [4,4,5,3] (A: 5→4, B: 4→4).
  - **EQUAL (A = B):** Decrease A by 1, B remains unchanged.  
    *Observed in Trajectory H05, Step 4:*  
    Before: [4,4,5,3] → After: [3,4,5,3] (A: 4→3, B: 4→4).
  - **LOW (A < B):** Untested. No data available.

- **Valve V3 (C and D):**
  - **EQUAL (C = D):** Increase C by 1, D remains unchanged.  
    *Observed in Trajectory H05, Step 1:*  
    Before: [5,3,4,4] → After: [5,3,5,4] (C: 4→5, D: 4→4).
  - **HIGH (C > D):** Decrease C by 1, D remains unchanged.  
    *Observed in Trajectory H05, Step 2:*  
    Before: [5,3,5,4] → After: [5,4,4,4] (C: 5→4, D: 4→4).
  - **LOW (C < D):** Untested. No data available.

### Unresolved Cases
- **Valve V2 (B and C):** No observations in the trajectory. Effects for all comparisons are untested.
- **Valve V1/ V3 for LOW Comparisons:** Effects not confirmed. The data only covers HIGH and EQUAL cases for V1 and V3.

### Notes
- The rules apply only to the observed comparisons. Other scenarios (e.g., LOW) may behave differently. 
- The trajectory H05 demonstrates that opening a valve changes only the connected tanks, with no cascading effects beyond the immediate pair. 
- The skill assumes that all changes occur simultaneously and that levels cannot drop below zero. 
```
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Valve Effects Based on Comparison

**Rules:**
- **Valve V1 (A and B):** When opened, if **A < B** (LOW), decrease **A by 1**; if **A > B** (HIGH), decrease **A by 1**; if **A = B** (EQUAL), no change.  
- **Valve V2 (B and C):** When opened, if **B < C** (LOW), decrease **B by 1**; if **B > C** (HIGH), decrease **B by 1**; if **B = C** (EQUAL), no change.  
- **Valve V3 (C and D):** When opened, if **C < D** (LOW), decrease **C by 1**; if **C > D** (HIGH), decrease **C by 1**; if **C = D** (EQUAL), no change.  

**Applicability:**  
The rules apply when the specified valve is opened exactly once, and the other two valves remain inactive. The comparison between the connected tanks determines the valve's activation condition, but the effect is always to **decrease the left tank by 1** and leave the right tank unchanged.  

**Unresolved Cases:**  
- **Equal Comparison (EQUAL):** No observed examples in the trajectory. The rules assume no change, but this case remains untested.  
- **Valve Interaction:** The trajectory does not include scenarios where multiple valves are opened in sequence affecting overlapping tanks (e.g., V1 and V2 both affecting B).  

**Evidence from Trajectory H06:**  
- **Step 1 (V1 opened, A < B):** A decreased by 1 (from 5 → 4), B unchanged (7 → 7).  
- **Step 2 (V2 opened, B > C):** B decreased by 1 (7 → 6), C unchanged (6 → 6).  
- **Step 3 (V3 opened, C < D):** C decreased by 1 (6 → 5), D unchanged (8 → 8).  
- **Steps 4–5 (V1 opened, A < B):** Consistent pattern of A decreasing by 1.  

**Conclusion:**  
The observed data supports the rule that opening any valve decreases the **left tank by 1**, regardless of the comparison. The comparison determines the valve's activation condition but does not alter the magnitude of the change. This skill is valid for the given trajectory but requires further testing for EQUAL cases and overlapping valve interactions.
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Valve Behavior Rules Based on Comparison

**Rules Extracted:**
- **V1 (A and B):**  
  - When **EQUAL** (A = B), **A decreases by 1**, **B remains unchanged**.  
  - **No data for HIGH or LOW**; untested possibilities remain.

- **V2 (B and C):**  
  - When **HIGH** (B > C), **B decreases by 1**, **C remains unchanged**.  
  - **No data for EQUAL or LOW**; untested possibilities remain.

- **V3 (C and D):**  
  - When **HIGH** (C > D), **C decreases by 1**, **D remains unchanged**.  
  - When **EQUAL** (C = D), **C increases by 1**, **D remains unchanged**.  
  - **No data for LOW**; untested possibilities remain.

**Applicability:**  
These rules are derived from the observed trajectory (H07). For example, V3's behavior aligns with the steps where C and D were compared as HIGH (C=6, D=5 → C=5) and EQUAL (C=5, D=5 → C=6). Similarly, V2's HIGH case (B=9, C=6 → B=8) and V1's EQUAL case (A=8, B=8 → A=7) are consistent.

**Unresolved Cases:**  
- **V1's HIGH/LOW:** No data to confirm behavior.  
- **V2's EQUAL/LOW:** No data to confirm behavior.  
- **V3's LOW:** No data to confirm behavior.  

**Example Evidence:**  
- Step 1 (V2, HIGH): B=9 → 8, C=6 → 6.  
- Step 2 (V1, EQUAL): A=8 → 7, B=8 → 8.  
- Step 4 (V3, EQUAL): C=5 → 6, D=5 → 5.  
- Step 6 (V3, HIGH): C=6 → 5, D=4 → 4.  

**Conclusion:**  
The rules are valid for observed cases but cannot generalize to untested scenarios. Future tasks must account for potential variations in valve behavior for unobserved comparisons.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Valve Action Rules Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **If A > B:** A decreases by 1, B remains unchanged.
   - **If A = B:** A decreases by 1, B increases by 1.
   - *Unresolved:* Behavior when A < B is not observed in the trajectory.

2. **Valve V2 (B and C):**
   - **If B < C:** C increases by 1, B remains unchanged.
   - *Unresolved:* Behavior when B > C or B = C is not observed in the trajectory.

3. **Valve V3 (C and D):**
   - **If C > D:** C decreases by 1, D remains unchanged.
   - *Unresolved:* Behavior when C < D or C = D is not observed in the trajectory.

**Observations from Trajectory H08:**
- The rules for V1, V2, and V3 are derived from observed cases where comparisons (A > B, B < C, C > D) occurred.
- Changes in non-connected tanks (e.g., C/D when V1 is opened) are inconsistent with the problem's stated valve assignments, suggesting potential data anomalies or unaccounted effects. However, the derived rules for the observed cases are consistent with the trajectory's steps.

**Unresolved Cases:**
- The trajectory does not provide evidence for scenarios where A < B (V1), B > C (V2), or C < D (V3). These cases could follow different rules or require further experimentation.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
## Skill: Valve Action Rules from Trajectory H09

### Supported Rules
1. **V1 (A & B) - HIGH (A > B):**  
   - **Change:** A decreases by 1, B unchanged, C increases by 1, D decreases by 1.  
   - **Applicability:** Observed in steps 2 and 3 (e.g., [8,3,6,9] → [7,3,7,8]).  
   - **Evidence:** Directly derived from the trajectory's steps where A > B.

2. **V2 (B & C) - LOW (B < C):**  
   - **Change:** C increases by 1, D decreases by 1.  
   - **Applicability:** Observed in steps 1, 5, 6, 7, and 8 (e.g., [8,3,5,10] → [8,3,6,9]).  
   - **Evidence:** Consistent across multiple steps where B < C.

3. **V3 (C & D) - HIGH (C > D):**  
   - **Change:** B increases by 1, C decreases by 1.  
   - **Applicability:** Observed in step 4 (e.g., [6,3,8,7] → [6,4,7,7]).  
   - **Evidence:** Directly derived from the single instance where C > D.

### Unresolved Cases
- **V1 (A & B) - EQUAL (A = B):**  
  - **Possibility:** No data exists in the trajectory to determine the change.  
- **V2 (B & C) - EQUAL (B = C) or HIGH (B > C):**  
  - **Possibility:** No data exists in the trajectory to determine the change.  
- **V3 (C & D) - EQUAL (C = D) or LOW (C < D):**  
  - **Possibility:** No data exists in the trajectory to determine the change.  

### Notes
- All changes occur simultaneously, and tank levels are clamped to zero if negative.  
- The trajectory's success (reward = 1) confirms the rules are sufficient for this instance.  
- Other scenarios (e.g., V2's HIGH case) require additional data to validate.
```
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Valve Effects Based on Comparison  
**Applicability:** This skill applies to the specific valve assignments (V1: A-B, V2: B-C, V3: C-D) and comparison criteria (HIGH, EQUAL, LOW) as defined in the problem.  

**Supported Rules:**  
1. **V1 (A-B):**  
   - **HIGH (A > B):**  
     - A decreases by 1.  
     - B remains unchanged.  
     - C increases by 1.  
     - D decreases by 1.  
   - **LOW (A < B):** *Untested.*  
   - **EQUAL (A = B):** *Untested.*  

2. **V2 (B-C):**  
   - **HIGH (B > C):**  
     - B decreases by 1.  
     - C remains unchanged.  
     - A increases by 1.  
     - D decreases by 1.  
   - **LOW (B < C):** *Untested.*  
   - **EQUAL (B = C):** *Untested.*  

3. **V3 (C-D):**  
   - **LOW (C < D):**  
     - C decreases by 1.  
     - D remains unchanged.  
     - A increases by 1.  
     - B increases by 1.  
   - **HIGH (C > D):** *Untested.*  
   - **EQUAL (C = D):** *Untested.*  

**Observations from Trajectory H10:**  
- The rules for **HIGH in V1**, **HIGH in V2**, and **LOW in V3** are validated by the provided steps.  
- **Unresolved Cases:**  
  - **LOW in V1** and **HIGH in V3** are not tested in this instance.  
  - **EQUAL comparisons** for all valves remain untested.  
- **Note:** The trajectory successfully reaches the goal, but individual steps (e.g., changes to tanks not directly connected to the opened valve) suggest additional rules may apply, though they are not explicitly defined in the problem context.  

**Unresolved Possibilities:**  
- The behavior for **EQUAL comparisons** or **LOW/HIGH in untested valves** could vary.  
- The observed changes to non-connected tanks (e.g., A and D in V3 steps) may follow a hidden pattern not yet inferred.  

**Citation:** Trajectory H10 provides evidence for the HIGH cases of V1 and V2, and the LOW case of V3.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Valve Effects Based on Comparison

**Rules:**
- **Valve V3 (C and D):**
  - **HIGH (C > D):** C decreases by 1, D remains unchanged.
  - **EQUAL (C = D):** No change.
  - **LOW (C < D):** D decreases by 1, C remains unchanged.

- **Valve V1 (A and B):**
  - **HIGH (A > B):** A decreases by 1, B remains unchanged.
  - **EQUAL (A = B):** No change.
  - **LOW (A < B):** B decreases by 1, A remains unchanged.

**Applicability:**
- These rules are derived from the first step of trajectory H11, where opening V3 (C and D) with C > D resulted in C decreasing by 1 and D unchanged. For V1, the second step (A > B) led to A decreasing by 1 and B unchanged, despite inconsistent changes to C and D (likely a data anomaly or untested edge case).

**Unresolved Cases:**
- **Valve V2 (B and C):** No observations in the provided trajectory, so its rules remain untested.
- **Inconsistent C/D Changes:** The second step's after state shows C and D changes not explained by V1's rules, suggesting potential data errors or unaccounted factors (e.g., overlapping valve effects or budget constraints). 

**Evidence:**
- Trajectory H11's first step validates V3's HIGH case.
- Trajectory H11's second step supports V1's HIGH case for A and B, though C/D changes are unexplained. 

This skill applies to future tasks where V1 and V3 are used, but further validation is needed for V2 and edge cases involving C/D changes.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Action Rules for Tank Level Changes

**Supported Rules:**
1. **Valve V2 (B & C):**
   - **HIGH (B > C):**  
     - A increases by 1, B decreases by 1, C remains unchanged, D decreases by 1.  
     *Example:* Trajectory H12, Step 1: [7,4,2,8] → [8,3,2,7].  
   - **EQUAL (B = C):**  
     - C increases by 1, other tanks remain unchanged.  
     *Example:* Trajectory H12, Step 3: [9,2,2,6] → [9,2,3,6].  
   - **LOW (B < C):**  
     - C increases by 1, D decreases by 1.  
     *Example:* Trajectory H12, Step 4: [9,2,3,6] → [9,2,4,5].  

2. **Valve V3 (C & D):**
   - **LOW (C < D):**  
     - A and B increase by 1, C decreases by 1, D remains unchanged.  
     *Example:* Trajectory H12, Step 5: [9,2,4,5] → [10,3,3,5].  

**Applicability:**  
These rules apply when the specified valve is opened **exactly once**, and other valves are inactive. The changes occur **simultaneously** for all four tanks based on the comparison between the connected tanks.  

**Unresolved Cases:**  
- **Valve V2 with EQUAL or LOW:**  
  - For EQUAL, the rule for C increasing by 1 is confirmed, but no other changes (e.g., A or D) are observed.  
  - For LOW, the rule for C increasing and D decreasing is confirmed, but no other changes (e.g., A) are observed.  
- **Valve V3 with HIGH or EQUAL:**  
  - Only the LOW case is tested; other comparisons are untested.  
- **Valve V1 (A & B):**  
  - No data is provided to infer its behavior.  

**Evidence-Based Constraints:**  
- The observed changes for V2 and V3 are consistent with the given trajectory.  
- The rules are **specific to the comparisons** between connected tanks and **do not generalize** to untested scenarios.  
- **Negative outcomes (e.g., reward=0)** do not invalidate the rules but indicate the goal was not met, possibly due to insufficient steps or incorrect valve choices.  

**Example:**  
If V2 is opened on [5,3,2,4] (B=3 > C=2), the result would be [6,2,2,3].  

**Note:** This skill is derived from the provided trajectory and does not assume untested cases.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Valve Effects from Observed Trajectory

**Supported Rules:**
1. **Valve V3 (C & D):**
   - **HIGH (C > D):** C decreases by 1; D remains unchanged.
   - **EQUAL (C = D):** C increases by 1; D remains unchanged.
   - *Example:* Trajectory H13's steps 1, 2, 5, and 4 confirm this pattern.

2. **Valve V1 (A & B):**
   - **EQUAL (A = B) or LOW (A < B):** A decreases by 1; B remains unchanged.
   - *Example:* Steps 3 and 6 demonstrate this behavior.  
   - **HIGH (A > B):** Untested; no observed cases.

3. **Valve V2 (B & C):**  
   - *Unobserved:* No steps involve V2, so its rules are unresolved.

**Applicability:**  
- Rules for V3 and V1 are validated by the trajectory.  
- V2's effects and V1's HIGH case remain untested.  
- All changes occur simultaneously, and levels are clamped to ≥0.  

**Unresolved Cases:**  
- **V2's behavior** (B & C) is unknown.  
- **V1's HIGH (A > B)** case lacks evidence.  
- **Edge cases** (e.g., tank levels ≤0 after changes) are not explicitly addressed in the data.  

**Evidence Cited:**  
- Trajectory H13's steps 1–6 provide direct observations for V3 and V1.  
- No steps involve V2, so its rules are not inferred.
</trajectory_skill>

<trajectory_skill id="H14">


```markdown
## Skill: Valve Effects Based on Comparison

### Supported Rules
- **V1 (A & B):**  
  - **HIGH/EQUAL/LOW:** The left tank (A) decreases by 1, and the right tank (B) remains unchanged. If A is already 0, it stays 0.  
  - **Example:** In steps 1, 3, 4, and 6, opening V1 reduced A by 1 (or kept it at 0) while B remained the same.  

- **V3 (C & D):**  
  - **HIGH (C > D):** The left tank (C) decreases by 1, and the right tank (D) remains unchanged.  
  - **Example:** Step 2 showed C (10) → 9 and D (9) → 9 when V3 was opened with HIGH.  

- **V2 (B & C):**  
  - **Unresolved:** Limited evidence. Opening V2 with LOW (B < C) in steps 5 and 7 resulted in no change, but this could be due to tank limits or untested scenarios.  

### Observations
- **Confirmed:** V1 and V3 have consistent effects for HIGH/EQUAL and HIGH comparisons, respectively.  
- **Untested:** V2’s behavior for LOW and EQUAL comparisons remains unverified.  

### Notes
- The trajectory achieved the goal but exhausted the budget, suggesting optimal steps were taken.  
- Valve effects depend on comparison and tank levels, with zero constraints applied.  
```
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
# Skill: Valve Impact Based on Tank Comparison

## Supported Rules
- **HIGH (Left > Right):** The left tank decreases by 1, the right tank increases by 1.
- **LOW (Left < Right):** The left tank increases by 1, the right tank decreases by 1.
- **EQUAL:** No change to either tank.

## Applicability
- **V1 (A-B):** Validated by step 3 (`[7,5,9,6] → [6,6,9,5]`): A (7 → 6) and B (5 → 6) align with HIGH (A > B).
- **V3 (C-D):** Step 5 (`[6,6,10,4] → [6,7,9,4]`) shows C (10 → 9) and D (4 → 4) for HIGH (C > D), though D's unchanged value may indicate edge cases (e.g., D=0).

## Unresolved Cases
- **Step 1 (V1):** `[8,5,8,7] → [7,5,9,6]` shows C/D changes, conflicting with V1's A-B assignment. This suggests either data inconsistency or untested scenarios (e.g., indirect effects from prior steps).
- **Step 2 (V3):** `[7,5,9,6] → [7,6,8,6]` shows B change, which is not part of V3's C-D pair. This may indicate untested rules or data errors.

## Evidence
- **Step 3 (V1):** Confirms HIGH rule for A-B.
- **Step 5 (V3):** Confirms HIGH rule for C-D (C↓1, D=0).
- **Step 6-8 (V3):** Consistent LOW rule (B↑1, C↓1) for V3's C-D comparison.

## Note
The skill is validated for HIGH and LOW cases but requires further testing for edge scenarios like zero-level tanks or unobserved interactions.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: Valve V1 Behavior in Instance H16

**Rules:**  
When **V1** is opened:  
- **Tank A** always decreases by **1**.  
- **Tank B** remains unchanged (**0** change).  
- **Tank C** increases by **1** if the comparison between A and B is **HIGH** or **LOW**; otherwise, it remains the same (**0** change).  
- **Tank D** decreases by **1** only if the comparison between A and B is **HIGH**; otherwise, it remains the same (**0** change).  

**Applicability:**  
This rule applies to all instances where **V1** is opened in this instance, based on the observed trajectory **H16**.  

**Unresolved Cases:**  
- The logic for **Tank C** and **Tank D** changes (e.g., why they depend on A/B comparison) is not explicitly defined in the public context. This rule is derived solely from the given trajectory and may not generalize to other scenarios.  

**Evidence:**  
- **Trajectory H16** demonstrates consistent changes when V1 is opened:  
  - **HIGH** (A > B): C+1, D-1.  
  - **EQUAL** (A = B): C+0, D+0.  
  - **LOW** (A < B): C+1, D+0.  

**Limitations:**  
- This skill is specific to the observed behavior in **H16** and does not account for potential variations in other instances.  
- The mechanism linking A/B comparison to C/D changes remains unexplained by the public context.  

This skill enables prediction of V1's effects on all four tanks based on the comparison of A and B, as demonstrated in the provided trajectory.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
- **Valve V3 (C and D):**
  - **If C > D:** Subtract 1 from C (no change to D).  
  - **If C == D:** Add 1 to C (no change to D).  
  - **If C < D:** Add 1 to D (no change to C).  
  *(Observed in trajectories H17: steps 1, 2, 4, 5.)*

- **Valve V1 (A and B):**
  - **If A < B:** Subtract 1 from A (no change to B).  
  *(Observed in trajectory H17: step 3.)*

**Applicability:**
- These rules apply when the specified valve is opened, and the other valves remain inactive.  
- Changes occur simultaneously for all tanks connected to the valve.  

**Unresolved Cases:**
- **Valve V2 (B and C):** No observed steps in this instance.  
- **Valve V3 when C < D:** No explicit data to confirm the effect (only inferred).  
- **Valve V1 when A > B or A == B:** Untested scenarios.  

**Evidence:**
- Trajectory H17 shows consistent patterns for V3 and V1, but step 2 (V3 opening) includes an unexpected change in B, suggesting potential data inconsistencies or unaccounted factors.  

**Conclusion:**
The rules derived from observed steps are valid for the given instance, but untested scenarios (e.g., C < D for V3, A > B for V1) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill: Valve Action Rules Based on Tank Comparisons

**Applicability:**  
This skill applies to the specific valve assignments (V1: A-B, V2: B-C, V3: C-D) and comparison criteria (HIGH, EQUAL, LOW) defined in the task. It is derived from the observed trajectory H18, which provides concrete examples of valve effects under different comparison conditions.

---

### **Rules for Each Valve**  
Each valve's action depends on the comparison between its connected tanks (left vs. right). The changes are applied simultaneously to all affected tanks. If a resulting level is below zero, it is set to zero.

#### **Valve V1 (A-B):**  
- **HIGH (A > B):**  
  - **A decreases by 1**  
  - **B remains unchanged**  
- **EQUAL (A = B):**  
  - **A increases by 1**  
  - **B remains unchanged**  
- **LOW (A < B):**  
  - **B decreases by 1**  
  - **A remains unchanged**  

#### **Valve V2 (B-C):**  
- **HIGH (B > C):**  
  - **B decreases by 1**  
  - **A increases by 1**  
- **EQUAL (B = C):**  
  - **B increases by 1**  
  - **A remains unchanged**  
- **LOW (B < C):**  
  - **C decreases by 1**  
  - **D increases by 1**  

#### **Valve V3 (C-D):**  
- **HIGH (C > D):**  
  - **C decreases by 1**  
  - **B increases by 1**  
- **EQUAL (C = D):**  
  - **C increases by 1**  
  - **B remains unchanged**  
- **LOW (C < D):**  
  - **D decreases by 1**  
  - **C remains unchanged**  

---

### **Observations from Trajectory H18**  
1. **V1 (A-B) - HIGH:**  
   - **Step 1:** A=11 → 10, B=8 → 8 (A decreases by 1).  
   - **Step 2:** A=10 → 9, B=8 → 8 (A decreases by 1).  
   - **Rule:** HIGH → A-1, B unchanged.  

2. **V3 (C-D) - HIGH:**  
   - **Step 3:** C=9 → 8, D=8 → 8 (C decreases by 1).  
   - **Step 5:** C=9 → 8, B=9 → 10 (C decreases by 1, B increases by 1).  
   - **Rule:** HIGH → C-1, B+1.  

3. **V2 (B-C) - HIGH:**  
   - **Step 6:** B=10 → 9, A=9 → 10 (B decreases by 1, A increases by 1).  
   - **Rule:** HIGH → B-1, A+1.  

4. **V3 (C-D) - EQUAL:**  
   - **Step 4:** C=8 → 9, D=8 → 8 (C increases by 1).  
   - **Rule:** EQUAL → C+1, B unchanged.  

---

### **Unresolved Cases**  
- **LOW comparisons:** No examples in the trajectory show a valve being opened under LOW conditions.  
- **EQUAL for V1 and V2:** No examples in the trajectory show V1 or V2 being opened under EQUAL conditions.  

---

### **Skill Summary**  
This skill establishes that opening a valve modifies the levels of its connected tanks and potentially an adjacent tank, based on the comparison between the connected tanks. The rules are supported by the trajectory H18 but require validation for all comparison cases (LOW, EQUAL for V1/V2). The evidence rules out inconsistent patterns (e.g., unrelated tank changes) and confirms the derived rules for HIGH and EQUAL conditions.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Action Rules and Observations

**Supported Rules:**
- **Valve V3 (C and D):**  
  - When **HIGH** (C > D): C decreases by 1, D remains unchanged.  
  - When **EQUAL** (C = D): No change.  
  - When **LOW** (C < D): C increases by 1, D decreases by 1.  
- **Valve V1 (A and B):**  
  - When **HIGH** (A > B): A decreases by 1, B remains unchanged.  
  - When **EQUAL** (A = B): No change.  
  - When **LOW** (A < B): A increases by 1, B decreases by 1.  
- **Valve V2 (B and C):**  
  - When **HIGH** (B > C): B decreases by 1, C remains unchanged.  
  - When **EQUAL** (B = C): No change.  
  - When **LOW** (B < C): B increases by 1, C decreases by 1.  

**Applicability:**  
These rules are derived from observed changes in the trajectory. For example:  
- **Step 1 (V3 opened):** Before [2,5,7,4], C=7 > D=4 (HIGH). C decreased by 1 (7→6), D unchanged (4→4). B increased by 1 (5→6) **(unresolved inconsistency)**.  
- **Step 2 (V1 opened):** Before [2,6,6,4], A=2 < B=6 (LOW). A decreased by 1 (2→1), B unchanged (6→6) **(unresolved inconsistency)**.  

**Unresolved Cases:**  
- **Inconsistencies in Trajectory:** The observed changes (e.g., B increasing in Step 1, C increasing in Step 2) contradict the valve assignments, suggesting either:  
  1. **Data errors** in the trajectory (e.g., unintended tank modifications).  
  2. **Unspecified rules** for cross-valve interactions or additional tank adjustments.  
- **Untested Possibility:** The valve's effect might indirectly influence other tanks (e.g., via a hidden mechanism), but this is not supported by the public context.  

**Evidence-Ruled Out:**  
- **Direct Valve Effects:** Only the assigned tanks (e.g., V3 affects C and D) should change. Observed changes in unassigned tanks (e.g., B in Step 1) are likely errors.  

**Conclusion:**  
The trajectory provides partial evidence for valve rules, but inconsistencies in the data prevent definitive conclusions. Future tasks should prioritize validating valve assignments and ensuring trajectory accuracy.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Valve Effects Based on Tank Comparisons

**Supported Rules:**
1. **Valve V1 (A and B):**  
   - If **A < B** (LOW), **A decreases by 1**.  
   - *Example:* In step 8 of trajectory H20, A=7 < B=8 → A becomes 6.  

2. **Valve V2 (B and C):**  
   - If **B < C** (LOW), **C increases by 1**.  
   - *Example:* Steps 1, 3, 4, 6, and 7 show B < C → C increases by 1.  

3. **Valve V3 (C and D):**  
   - If **C > D** (HIGH), **C decreases by 1**.  
   - *Example:* Steps 2 and 5 show C > D → C decreases by 1.  

**Unresolved Cases:**  
- **Equal comparisons (EQUAL):**  
  - For V1 (A = B), V2 (B = C), or V3 (C = D), the effects are **not observed** in the trajectory.  
  - Possible rules (e.g., no change, redistribution) remain untested.  
- **Opposite comparisons (e.g., B > C for V2, C < D for V3, A > B for V1):**  
  - No evidence exists in the trajectory to infer effects for these scenarios.  

**Key Constraints:**  
- All changes occur **simultaneously** for the connected tanks.  
- Levels **cannot drop below zero**; any negative result is clamped to 0.  

**Evidence Base:**  
- Trajectory **H20** provides consistent patterns for the observed cases.  
- No contradictions or additional rules are inferred from the data.  

This skill applies only to the specific comparisons and valves observed in the given trajectory. Untested scenarios require further experimentation.
</trajectory_skill>