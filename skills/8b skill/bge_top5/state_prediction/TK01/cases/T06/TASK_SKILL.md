<trajectory_skill id="H09">


### Skill: Valve Delta Rules for Comparison Cases

**Supported Rules:**
- **V1 (A-B):**
  - **EQUAL (A = B):** Delta = `[0, +1, 0, 0]`  
    *Example:* Step 2: `[7,7,5,6]` → `[7,8,5,6]` (B increases by 1).
  - **LOW (A < B):** Delta = `[-1, +1, 0, 0]`  
    *Example:* Step 3: `[7,8,5,6]` → `[6,9,4,6]` (A decreases by 1, B increases by 1).
  - **HIGH (A > B):** *Unresolved* (no observed cases).

- **V2 (B-C):**
  - **HIGH (B > C):** Delta = `[0, +1, 0, +1]`  
    *Example:* Step 4: `[6,9,4,6]` → `[6,10,4,7]` (B increases by 1, D increases by 1).
  - **EQUAL (B = C):** *Unresolved* (no observed cases).
  - **LOW (B < C):** *Unresolved* (no observed cases).

- **V3 (C-D):**
  - **EQUAL (C = D):** Delta = `[0, 0, 0, +1]`  
    *Example:* Step 1: `[7,7,5,5]` → `[7,7,5,6]` (D increases by 1).
  - **LOW (C < D):** Delta = `[0, 0, 0, +1]`  
    *Example:* Step 5: `[5,10,3,8]` → `[5,10,3,9]` (D increases by 1).
  - **HIGH (C > D):** *Unresolved* (no observed cases).

**Observations:**
- **V3** consistently increases D by 1 regardless of comparison case (EQUAL or LOW). This suggests the delta for V3 is fixed at `[0, 0, 0, +1]` for all cases.
- **V2** in HIGH cases increases B and D by 1, but no evidence for other comparison cases.
- **V1** in EQUAL and LOW cases modifies A and B predictably, but no data for HIGH.

**Unresolved Cases:**
- **V1's HIGH** (A > B) and **V2's EQUAL/LOW** and **V3's HIGH** remain untested. Future trajectories may reveal these rules.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill: Valve Delta Rules Based on Comparison Cases

**Supported Rules:**
1. **Valve V1 (A and B):**
   - **LOW (A < B):** Delta vector `[-1, +1, 0, 0]`  
     *Example:* From `[2,5,9,8]` to `[1,6,8,8]` (A decreases by 1, B increases by 1).
   - **Unresolved:** No data for **HIGH (A > B)** or **EQUAL (A == B)** cases.

2. **Valve V2 (B and C):**
   - **LOW (B < C):** Delta vector `[0, -1, +1, 0]`  
     *Example:* From `[2,6,8,9]` to `[2,5,9,8]` (B decreases by 1, C increases by 1).
   - **EQUAL (B == C):** Delta vector `[0, 0, +1, 0]`  
     *Example:* From `[0,7,7,8]` to `[0,7,8,8]` (C increases by 1).
   - **Unresolved:** No data for **HIGH (B > C)**.

3. **Valve V3 (C and D):**
   - **EQUAL (C == D):** Delta vector `[0, 0, 0, +1]`  
     *Example:* From `[2,6,8,8]` to `[2,6,8,9]` (D increases by 1).
   - **Unresolved:** No data for **LOW (C < D)** or **HIGH (C > D)**.

**Observations:**
- The trajectory provides evidence for **LOW** and **EQUAL** cases for V2 and V3, and **LOW** for V1.  
- **HIGH** cases for all valves remain untested.  
- All deltas are applied simultaneously to the four tanks, with non-connected tanks unchanged (e.g., V3 affects only C and D).  
- The rules are derived from the given steps, but no generalization to unobserved cases is possible.  

**Unresolved Cases:**
- **Valve V1 HIGH (A > B):** No examples in the trajectory.  
- **Valve V2 HIGH (B > C):** No examples in the trajectory.  
- **Valve V3 LOW (C < D) and HIGH (C > D):** No examples in the trajectory.  

**Applicability:**
- Use the rules for **LOW** and **EQUAL** cases as observed. For **HIGH** cases, predictions are untested and require further data.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Valve Action Rules and Comparison Cases  
**Applicability:**  
- **Valve V3 (C and D):**  
  - **Comparison Case LOW (C < D):**  
    - Δ = [0, 0, -1, +1]  
    - *Example:* Trajectory H14, Step 1: [9,10,7,10] → [8,10,6,11] (C: -1, D: +1).  
  - **Untested Cases:**  
    - HIGH or EQUAL for V3.  

- **Valve V2 (B and C):**  
  - **Comparison Case HIGH (B > C):**  
    - Δ = [0, +1, 0, +1]  
    - *Example:* Trajectory H14, Steps 2–7: B increases by 1, D increases by 1 (e.g., [8,10,6,11] → [8,11,6,12]).  
  - **Untested Cases:**  
    - LOW or EQUAL for V2.  

**Observations:**  
- **Confirmed Rules:**  
  - V3’s LOW case reliably reduces C and increases D.  
  - V2’s HIGH case increases B and D (contradicts initial valve assignment to B and C).  
- **Unresolved:**  
  - V2’s effect on D violates the stated valve assignments. Possible errors in problem setup or unobserved rules.  
  - No evidence for V2’s LOW/EQUAL cases or V3’s HIGH/EQUAL cases.  

**Caveats:**  
- The observed V2 behavior (affecting D) contradicts the stated valve assignments. This may indicate a typo in the problem or unaccounted interactions.  
- The skill assumes the given steps are correct and derives rules from them, even if they conflict with the initial context.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **V2 (B < C):** Delta vector `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V1 (A > B):** Delta vector `[+1, 0, +1, 0]` (A increases by 1, C increases by 1).  

**Applicability:**  
- These rules are derived from trajectory **H17** (steps 1 and 2).  
- **V2's LOW case** (B < C) and **V1's HIGH case** (A > B) are explicitly validated.  
- Other comparison cases (EQUAL, HIGH for V1, etc.) remain **untested** and require further evidence.  

**Unresolved Cases:**  
- **V1's EQUAL or LOW cases** (A = B or A < B) and **V2's EQUAL or HIGH cases** (B = C or B > C) are not covered by the provided data.  
- The effect of **V3** (C and D) is entirely untested.  

**Observations:**  
- The trajectory shows that opening a valve affects **all four tanks** simultaneously, not just the connected ones. For example, V2's LOW case reduces D, and V1's HIGH case increases C.  
- The **budget exhaustion** (reward 0) indicates the goal [10,2,11,3] was not achieved, but this does not invalidate the delta rules.  

**Example:**  
For **V2** with **LOW** (B < C):  
- Before: `[6, 3, 6, 4]` → After: `[6, 2, 7, 3]` (delta: `[0, -1, +1, -1]`).  
For **V1** with **HIGH** (A > B):  
- Before: `[6, 2, 7, 3]` → After: `[7, 2, 8, 3]` (delta: `[+1, 0, +1, 0]`).  

**Note:** This skill applies only to the rules explicitly validated by the given trajectory. Other scenarios may require additional data.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Valve Delta Rules for Comparison Cases  
**Supported Rules:**  
- **V2 (B vs C):**  
  - **EQUAL (B == C):** Apply `[0, 0, +1, 0]` (C increases by 1).  
  - **LOW (B < C):** Apply `[0, -1, +1, -1]` (B decreases by 1, C increases by 1, D decreases by 1).  
- **V3 (C vs D):**  
  - **HIGH (C > D):** Apply `[+1, 0, +1, 0]` (A and C increase by 1).  
- **V1 (A vs B):**  
  - **HIGH (A > B):** Apply `[+1, 0, +1, 0]` (A and C increase by 1).  

**Unresolved Cases:**  
- **V2 (B > C):** No evidence for delta vector.  
- **V3 (EQUAL or LOW):** No evidence for delta vector.  
- **V1 (EQUAL or LOW):** No evidence for delta vector.  

**Observations from Trajectory H19:**  
- The delta vectors are consistent across steps (e.g., V2’s LOW case in steps 2 and 4).  
- The reward of 0 (budget exhaustion) does not affect the inferred rules but confirms the steps’ validity.  

**Notes:**  
- The delta vectors for V2’s LOW and V3’s HIGH cases involve simultaneous changes to all four tanks, even though the valve only affects two.  
- The same delta vector `[+1, 0, +1, 0]` applies to both V1’s HIGH and V3’s HIGH cases, suggesting shared rules for certain comparisons.  
- Unresolved cases (e.g., V2’s HIGH) require further data to determine their delta vectors.
</trajectory_skill>