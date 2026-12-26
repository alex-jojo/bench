<trajectory_skill id="H01">


### Skill for Trajectory H01

**Supported Rules:**

1. **K1 (AB):**
   - **Direct:** Removes track **AE** (observed in step 7).
   - **Indirect:** Adds direct track **AB** (observed in step 5).
   - **Disconnected:** Adds track **CE** (observed in step 2).

2. **K2 (CD):**
   - **Direct:** Adds track **AC** (observed in step 8).
   - **Indirect:** Removes track **BC** (observed in step 3).
   - **Disconnected:** Adds track **DE** (observed in step 4).

3. **K3 (BE):**
   - **Direct:** Removes track **BE** (observed in step 1).
   - **Indirect:** Adds track **CD** (observed in step 6).

**Applicability:**
- These rules apply based on the **pre-press relationship** of the inspection pair (direct, indirect, disconnected).
- Each button's effect is consistent for the same relationship across the trajectory (e.g., K1 always adds CE when AB is disconnected, as in step 2).

**Unresolved Cases:**
- **K3 (BE):** No observation for when BE is disconnected (no path exists). The effect in this case is untested.
- **K1 (AB):** If AB is direct and the button is pressed again (e.g., after step 7), the effect (removing AE) is not confirmed to be repeatable in other states.

**Evidence:**
- Rules derived from trajectory **H01**, steps 1–8. All tested cases align with the observed edits. Unresolved cases are not covered by the provided data.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance

**Rules Observed from Trajectory H02:**

1. **K1 (AB):**  
   - **When AB is disconnected (no direct or indirect route)**: Pressing K1 adds **CE**.  
   - *Evidence*: Step 3 (before: no AB or path; after: added CE).  

2. **K2 (CD):**  
   - **When CD is indirect (connected via other stations)**: Pressing K2 removes **BC**.  
     *Evidence*: Step 1 (before: CD connected via A/B; after: removed BC).  
   - **When CD is disconnected (no route)**: Pressing K2 adds **DE**.  
     *Evidence*: Step 4 (before: CD disconnected; after: added DE to connect D to E).  

3. **K3 (BE):**  
   - **When BE is disconnected**: Pressing K3 removes **AD**.  
     *Evidence*: Step 2 (before: BE disconnected; after: removed AD).  
   - **When BE is indirect (connected via D)**: Pressing K3 adds **CD**.  
     *Evidence*: Step 5 (before: BE connected via D; after: added CD).  

**Unresolved Cases:**  
- The rule for K3 (BE) removing AD when disconnected is untested in other states.  
- No evidence for K2 (CD) when direct (e.g., CD already present).  
- No evidence for K1 (AB) when direct or indirect (only tested when disconnected).  

**Application:**  
Use these rules to predict edits based on the inspection pair’s pre-press relationship. For example, if K2 is pressed and CD is indirect, remove BC; if disconnected, add DE.  

**Caveat:**  
These rules apply to this instance but may vary in other states. Always verify relationships before applying edits.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Instance H09

**Supported Rules:**
1. **K1 (AB) when relationship is disconnected (A-B not connected):**  
   - **Action:** Adds a track connecting to **E** (e.g., CE in step 2).  
   - **Observation:** Trajectory H09, step 2: Pressing K1 (AB) when disconnected added CE.  

2. **K2 (CD) when relationship is disconnected (C-D not connected):**  
   - **Action:** Adds a track connecting **D to E** (DE in step 3).  
   - **Observation:** Trajectory H09, step 3: Pressing K2 (CD) when disconnected added DE.  

3. **K1 (AB) when relationship is direct (A-B connected):**  
   - **Action:** Removes a track connected to **B** (e.g., BD in step 6).  
   - **Observation:** Trajectory H09, step 6: Pressing K1 (AB) when direct removed BD.  

4. **K3 (BE) when relationship is disconnected (B-E not connected):**  
   - **Action:** Removes a track not involving **B or E** (AD in step 1).  
   - **Observation:** Trajectory H09, step 1: Pressing K3 (BE) when disconnected removed AD.  

**Unresolved Cases:**
- **K3 (BE) when relationship is indirect (B-E connected via other stations):** No change (step 4).  
- **K2 (CD) when relationship is direct (C-D connected):** No change (step 5).  
- **K1 (AB) when relationship is direct (A-B connected):** Inconsistent behavior (step 6: removed BD; step 7: no change).  

**Conclusion:**  
The button actions for **K1** and **K2** align with adding tracks to connect to **E** or removing tracks adjacent to the inspection pair’s stations when the relationship is direct. **K3**’s behavior is less consistent, with one instance of removing a non-related track. Further evidence is needed to confirm rules for **K3** and resolve inconsistencies in **K1**’s direct relationship actions.  

**Cited Trajectories:**  
- H09: Steps 1, 2, 3, 6, 7.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Button Press Actions

**Observed Rules from Trajectory H10:**

1. **K1 (AB inspection pair):**
   - **If relationship is *indirect* (A and B not directly connected but linked via E):**  
     → **Add AB.**  
     *Evidence:* Step 1 of H10: Initial state has no AB, but A-E and B-E connect A and B. Pressing K1 adds AB.
   - **If relationship is *direct* (AB already present):**  
     → **Remove BD.**  
     *Evidence:* Step 2 of H10: AB is present, and pressing K1 removes BD (unrelated to AB).

2. **K3 (BE inspection pair):**
   - **If relationship is *direct* (BE present):**  
     → **Remove BE.**  
     *Evidence:* Step 3 of H10: BE is present, and pressing K3 removes it.

3. **K2 (CD inspection pair):**
   - **If relationship is *direct* (CD present):**  
     → **Add AC.**  
     *Evidence:* Step 4 of H10: CD is present, and pressing K2 adds AC.

**Unresolved Cases:**  
- The rule for K1 when the relationship is *direct* (removing BD) is untested in other states.  
- No evidence for K1 when the relationship is *disconnected* (A and B not connected at all).  
- No evidence for K2 or K3 when the relationship is *indirect* or *disconnected*.

**Skill Summary:**  
- **K1:**  
  - *Indirect* (A-B via E): Add AB.  
  - *Direct* (AB present): Remove BD (specific to this trajectory).  
- **K3:** *Direct* (BE present): Remove BE.  
- **K2:** *Direct* (CD present): Add AC.  

**Note:** Rules are provisional and derived from H10. Untested scenarios (e.g., K1 with *disconnected* A-B) remain unresolved.
</trajectory_skill>

<trajectory_skill id="H15">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Supported Rules from Trajectory H15:**

1. **K3 (BE) Button Behavior:**
   - **When BE is disconnected (no route between B and E):**  
     Pressing K3 removes a track **not connected to B or E** (e.g., AD in step 1 of H15).
   - **When BE is indirectly connected (e.g., B-D-E):**  
     Pressing K3 adds **CD**, which connects C and D, facilitating future connections (e.g., step 3 of H15).

2. **K2 (CD) Button Behavior:**
   - **When CD is disconnected (no route between C and D):**  
     Pressing K2 adds **DE**, connecting D to E (step 2 of H15).
   - **When CD is directly connected (CD present):**  
     Pressing K2 adds **AC**, a goal-relevant track (step 4 of H15).

**Unresolved Cases:**
- No evidence yet confirms whether these rules apply universally (e.g., if K3 removes different tracks when BE is disconnected in other contexts).
- The choice of specific tracks to add/remove (e.g., CD, DE, AC) may depend on the current map state, not just the inspection pair’s relationship.

**Trajectory Evidence:**
- **H15** demonstrates these rules in steps 1–4, achieving the goal by iteratively removing irrelevant tracks and adding goal-specific connections.
</trajectory_skill>