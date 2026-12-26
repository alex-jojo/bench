<trajectory_skill id="H01">


### Provisional Skill for Button Press Effects

**Rules Derived from Trajectory H01:**

1. **K1 (AB):**
   - **Indirect Relationship (AB connected via D):**  
     Pressing K1 removes a track on the indirect path between A and B (e.g., `BD` in step 2).  
   - **Disconnected Relationship (AB not connected):**  
     Pressing K1 adds a track connecting A to a station adjacent to B (e.g., `AC` in step 4).

2. **K2 (CD):**
   - **Direct Relationship (CD present):**  
     Pressing K2 removes the direct track `CD` (step 1).  
   - **Indirect Relationship (CD connected via A):**  
     Pressing K2 removes a track on the indirect path (e.g., `AD` in step 5).  
   - **Disconnected Relationship (CD not connected):**  
     Pressing K2 adds a track unrelated to CD (e.g., `BE` in step 6), though the purpose is unclear.

3. **K3 (BE):**
   - **Disconnected Relationship (BE not connected):**  
     Pressing K3 adds a track connecting E to another station (e.g., `DE` in step 3).

**Unresolved Cases:**
- **K2 (CD) with Disconnected Relationship:**  
  Adding `BE` does not directly connect C and D. This action lacks an obvious pattern and may depend on other contextual factors not observed here.
- **K3 (BE) with Disconnected Relationship:**  
  Adding `DE` instead of directly connecting B and E suggests the rule might prioritize connecting E to other stations, but further evidence is needed to confirm this.

**Applicability:**
- Rules are supported by trajectory H01, but generalization requires testing in other states.  
- Actions on tracks not in the inspection pair (e.g., `BD`, `AD`, `BE`) are inferred from observed edits.  

**Citations:**
- Step 2 (H01): K1 removes `BD` when AB is indirect.  
- Step 4 (H01): K1 adds `AC` when AB is disconnected.  
- Step 1 (H01): K2 removes `CD` when CD is direct.  
- Step 5 (H01): K2 removes `AD` when CD is indirect.  
- Step 6 (H01): K2 adds `BE` when CD is disconnected.  
- Step 3 (H01): K3 adds `DE` when BE is disconnected.
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill for Button Press Effects

**Observed Rules from Trajectory H11:**

1. **K1 (AB):**
   - **Direct (AB exists):** Adds **CE** (e.g., Step 1).
   - **Indirect (AB not directly connected, but connected via other stations):** Removes a track connected to **B** (e.g., Step 4: removes **BD**; Step 6: removes **BD** again).
   - **Disconnected (AB has no path):** Adds **AC** (e.g., Step 4, though this step’s relationship is indirect, not disconnected—this may require further validation).

2. **K2 (CD):**
   - **Direct (CD exists):** Removes **CD** (e.g., Step 5).

3. **K3 (BE):**
   - **Indirect (BE not directly connected):** Adds **BE** (e.g., Step 2).
   - **Direct (BE exists):** Removes a track connected to **B** (e.g., Step 3: removes **AB**; Step 6: removes **BD**).

---

**Supported Rules:**
- **K2** consistently removes **CD** when **CD** is direct (Step 5).
- **K3** adds **BE** when **BE** is indirect (Step 2) and removes a track connected to **B** (e.g., **AB**, **BD**) when **BE** is direct (Steps 3 and 6).
- **K1** adds **CE** when **AB** is direct (Step 1) and removes a track connected to **B** (e.g., **BD**) when **AB** is indirect (Steps 4 and 6).

**Unresolved Cases:**
- **K1**’s behavior when **AB** is disconnected (e.g., Step 4’s relationship was indirect, not disconnected) is unclear. The rule for "disconnected" may not have been tested in this trajectory.
- **K1**’s addition of **CE** when **AB** is direct appears unique and may not align with other buttons’ logic (e.g., adding a track not directly tied to the inspection pair).

---

**Conclusion:**
- **K1** and **K3** modify tracks connected to **B** based on the inspection pair’s relationship.
- **K2** directly removes the inspection pair’s track when it is present.
- Further testing is needed to validate **K1**’s "disconnected" rule and the logic behind **CE** addition in Step 1.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Button Actions

**Observed Rules from Trajectory H14:**

1. **K2 (CD):**
   - **Direct (CD present):** Removes **CD** (Step 1).
   - **Indirect (C-D connected via A):** Removes **AC** (Step 4).

2. **K3 (BE):**
   - **Disconnected (no B-E connection):** Adds **DE** (Step 2).
   - **Indirect (B-D-E connected):** Adds **BE** (Step 3).
   - **Direct (BE present):** Removes **BD** (Step 6).

3. **K1 (AB):**
   - **Direct (AB present):** Adds **CE** (Step 5).
   - **Disconnected (no A-B connection):** Removes **AC** (Step 7).

**Applicability:**  
These rules are inferred from the trajectory and apply to the observed states. For example:
- Pressing **K2** when **C-D** are **directly** connected removes **CD**.
- Pressing **K3** when **B-E** are **disconnected** adds **DE** to indirectly connect them.
- Pressing **K1** when **A-B** are **disconnected** removes **AC**, which may be part of an indirect path.

**Unresolved Cases:**  
- The rule for **K1** when **A-B** are **indirectly** connected is untested (no such step in H14).
- The target track for **K2** when **C-D** are **indirectly** connected (e.g., via **A**) may vary (e.g., **AC** was removed in Step 4, but other tracks could be targeted).

**Citations:**  
- Trajectory **H14** confirms the above edits for the listed relationships.  
- No conflicting evidence is present in this trajectory.  

**Note:** These rules are provisional and may require further testing in new states.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**

- **K3 (BE):**  
  - *If B and E are indirect*, pressing K3 **adds** track BE.  
  - *If B and E are direct*, pressing K3 **removes** track BE.  
  *(Observed in H19 steps 1 and 3.)*

- **K1 (AB):**  
  - *If A and B are direct*, pressing K1 **adds** track CE.  
  - *If A and B are indirect*, pressing K1 **removes** track BD.  
  *(Observed in H19 steps 2 and 5.)*

- **K2 (CD):**  
  - *If C and D are disconnected*, pressing K2 **removes** track CD (though CD was absent in H19 step 4, suggesting this may be an edge case or error).  
  *(Only tested once in H19 step 4.)*

**Unresolved:**  
- K2's behavior for other relationships (direct/indirect) is untested.  
- K1's behavior when A and B are disconnected (not observed in this trajectory).  
- No evidence for K2's effect when CD is present.  

**Trajectory Evidence:**  
- H19 step 1: K3 adds BE (B-E indirect).  
- H19 step 3: K3 removes BE (B-E direct).  
- H19 step 2: K1 adds CE (A-B direct).  
- H19 step 5: K1 removes BD (A-B indirect).  
- H19 step 4: K2 removes CD (C-D disconnected).
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance

**Observed Rules:**

1. **K1 (AB):**
   - **If AB is direct (track exists):** Pressing K1 adds **CE**.  
     *(Observed in H20 Step 1: Initial state has AB, CE added after K1.)*

2. **K2 (CD):**
   - **If CD is direct (track exists):** Pressing K2 removes **CD**.  
     *(Observed in H20 Step 2: CD removed after K2 when CD was present.)*
   - **If CD is indirect (connected via E):** Pressing K2 removes **AD**.  
     *(Observed in H20 Step 4: AD removed after K2 when CD was not present but C–D were connected via E.)*

3. **K3 (BE):**
   - **If BE is indirect (no direct track but connected via A):** Pressing K3 adds **BE**.  
     *(Observed in H20 Step 3: BE added after K3 when BE was not present but B–E were connected via A.)*

**Unresolved Cases:**
- **K2 (CD):** No evidence for actions when CD is disconnected (no path between C and D).
- **K1 (AB):** No evidence for actions when AB is indirect or disconnected.
- **K3 (BE):** No evidence for actions when BE is disconnected (no path between B and E).

**Application:**  
Use the above rules for the given relationships. For untested scenarios (e.g., K2 with disconnected CD), avoid assumptions and treat as unresolved.  

**Citations:**  
- H20 Step 1: K1 adds CE when AB is direct.  
- H20 Step 2: K2 removes CD when CD is direct.  
- H20 Step 3: K3 adds BE when BE is indirect.  
- H20 Step 4: K2 removes AD when CD is indirect.
</trajectory_skill>