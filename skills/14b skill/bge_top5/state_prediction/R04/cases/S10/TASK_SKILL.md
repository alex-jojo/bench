<trajectory_skill id="H08">


### Provisional Skill for Button Actions

**Observed Rules from Trajectory H08:**

1. **K1 (AB inspection pair):**
   - **If AB is indirect** (no direct track, but connected via other stations):  
     Pressing K1 **adds AB**.  
     *Example*: Step 1 of H08 (AB was indirect → added AB).
   - **If AB is direct** (track AB exists):  
     Pressing K1 **adds CE**.  
     *Example*: Step 2 of H08 (AB was direct → added CE).

2. **K2 (CD inspection pair):**
   - **If CD is indirect** (C and D connected via B):  
     Pressing K2 **removes BD**.  
     *Example*: Step 3 of H08 (CD indirect → removed BD).
   - **If CD is disconnected** (no path between C and D):  
     Pressing K2 **adds CD**.  
     *Example*: Step 4 of H08 (CD disconnected → added CD).
   - **If CD is direct** (track CD exists):  
     Pressing K2 **removes AB**.  
     *Example*: Step 5 of H08 (CD direct → removed AB).

**Unresolved Cases:**
- The rule for K1 when AB is direct (adding CE) lacks a clear pattern or justification from the trajectory.
- The rule for K2 when CD is direct (removing AB) is arbitrary and not explained by the inspection pair or station connections.
- No evidence is provided for K3 (BE inspection pair) in this trajectory, so its behavior remains untested.

**Applicability:**
- These rules apply to the observed transitions in H08. Other possibilities (e.g., K1 toggling AB or K2 affecting other tracks) are not ruled out by the evidence.  
- Trajectory H08 supports these rules, but further testing is needed to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H09">


**Skill:**  
For button **K3** (inspection pair BE):  
- If BE is **direct** (track present), pressing K3 **removes BE** (observed in H09 step 1).  
- If BE is **indirect** (connected via other stations), pressing K3 **adds AC** (H09 step 2).  
- If BE is **disconnected**, pressing K3 **adds DE** (H09 step 5).  

For button **K2** (inspection pair CD):  
- If CD is **indirect** (connected via A), pressing K2 **removes BD** (H09 step 3).  

For button **K1** (inspection pair AB):  
- If AB is **disconnected**, pressing K1 **removes AD** (H09 step 4).  

**Notes:**  
- These rules are derived from the H09 trajectory and apply to the observed relationships.  
- Unresolved cases: The effect of K3 on BE when indirect or disconnected may vary in other contexts (e.g., different track configurations).  
- Other buttons (K1, K2) have limited evidence (single step each) and require further testing.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Button K2 (CD)

**Observed Rules:**
- **When CD is disconnected (no route exists between C and D):** Pressing K2 adds the direct track **CD**.
- **When CD is indirectly connected (via other stations):** Pressing K2 removes the track **BD**.
- **When CD is directly connected (track CD exists):** Pressing K2 removes the track **BE**.

**Applicability:**
- These rules apply to the trajectory **H11**, where:
  - **Step 2:** CD was indirectly connected (via A-B-D), and **BD** was removed.
  - **Step 3:** CD was disconnected, and **CD** was added.
  - **Step 4:** CD was directly connected, and **BE** was removed.

**Unresolved Cases:**
- The rules are derived from a single trajectory and may not generalize to other states. For example, if CD is indirectly connected via a different path (e.g., C-E-D), the action might target a different track (e.g., **CE** or **ED**).
- The choice of specific tracks to add/remove (e.g., **BD** vs. **BE**) might depend on unobserved factors or other rules not tested in this instance.

**Citations:**
- Trajectory **H11** confirms the observed effects of K2 under different CD relationships.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance

**Observed Rules from Trajectory H14:**

1. **K2 (CD)**  
   - **If relationship between C and D is disconnected**, pressing K2 **adds CD**.  
   - *Evidence*: Step 2: Initial tracks `["AD"]` (no CD), after pressing K2, CD is added.  

2. **K3 (BE)**  
   - **If relationship between B and E is direct** (track BE exists), pressing K3 **removes BE**.  
     - *Evidence*: Step 1: Initial tracks `["AD", "BE"]`, after pressing K3, BE is removed.  
   - **If relationship between B and E is disconnected** (no BE track), pressing K3 **adds DE**.  
     - *Evidence*: Step 3: Initial tracks `["AD", "CD"]` (no BE), after pressing K3, DE is added.  

3. **K1 (AB)**  
   - **If relationship between A and B is disconnected** (no AB track), pressing K1 **removes AD**.  
     - *Evidence*: Step 4: Initial tracks `["AD", "CD", "DE"]` (no AB), after pressing K1, AD is removed.  

**Applicability and Uncertainties:**  
- These rules are derived from a single trajectory and may not generalize to all states. For example, the effect of K3 when BE is disconnected (adding DE instead of BE) is context-dependent and requires further validation.  
- **Unresolved cases**:  
  - What happens if K3 is pressed when BE is indirectly connected (e.g., via another station)?  
  - What tracks are edited for K1 when AB is direct or indirectly connected?  

**Trajectory ID**: H14  
**Key Observations**:  
- Direct edits on inspection pairs (K2, K3) when their relationship is disconnected/direct.  
- Non-intuitive edits (e.g., K3 adding DE instead of BE) suggest context-dependent logic.  

**Skill Summary**:  
Press K2 to add CD when C and D are disconnected. Press K3 to remove BE when it exists, or add DE when it does not. Press K1 to remove AD when A and B are disconnected. These actions were observed in trajectory H14 but require further testing for generalization.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Button Actions

**Rules Established:**

1. **K2 (CD):**
   - **Disconnection (CD not present):** Add CD.  
     *Evidence:* Step 2 (H18) adds CD when CD is disconnected.
   - **Direct Connection (CD present):** Remove CD.  
     *Evidence:* Step 4 (H18) removes CD when CD is direct.

2. **K3 (BE):**
   - **Disconnection (BE not present):** Add DE.  
     *Evidence:* Step 1 (H18) adds DE when BE is disconnected.

3. **K1 (AB):**
   - **Direct Connection (AB present):** Add CE.  
     *Evidence:* Step 3 (H18) adds CE when AB is direct.
   - **Disconnection (AB not present):** Unclear.  
     *Observation:* Step 5 (H18) removes AD, which is not the inspection pair (AB). This may be an untested possibility or a rule not yet confirmed.

---

**Unresolved Cases:**
- **K1 (AB) when disconnected:** The action removes AD, which is unrelated to the inspection pair AB. This could be an untested possibility or an error in the trajectory. No evidence supports a consistent rule for this case.

**Conclusion:**  
The rules for K2 and K3 are confirmed by the trajectory. For K1, only the direct-connection rule is established. The disconnected case for K1 remains unverified and requires further testing.
</trajectory_skill>