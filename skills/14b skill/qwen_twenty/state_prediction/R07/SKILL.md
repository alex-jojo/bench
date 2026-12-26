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

<trajectory_skill id="H02">


### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules (from trajectory H02):**

- **K1 (AB):**  
  - If **AB is direct** (track AB exists): **Add CE**.  
  - If **AB is indirect** (connected via D): **Remove AD**.  
  - If **AB is disconnected**: **Add AC**.  

- **K2 (CD):**  
  - If **CD is disconnected**: **Add BE**.  
  - If **CD is indirect** (connected via E): **Remove BE**.  

- **K3 (BE):**  
  - If **BE is disconnected**: **Add DE**.  
  - If **BE is direct** (track BE exists): **Remove BD**.  

**Applicability:**  
These rules are supported by the trajectory's observed transitions. Each button's action depends on the **pre-press relationship** of its assigned inspection pair (AB, CD, BE). The target track for the edit is determined by the relationship, not the inspection pair itself.  

**Unresolved Cases:**  
- No evidence for K2 (CD) when **CD is direct** (not observed in this trajectory).  
- No evidence for K3 (BE) when **BE is indirect** (not observed).  

**Evidence from H02:**  
- K1: Direct → CE added (step 3); Indirect → AD removed (step 5); Disconnected → AC added (step 7).  
- K2: Disconnected → BE added (step 2); Indirect → BE removed (step 6).  
- K3: Disconnected → DE added (step 1); Direct → BD removed (step 4).  

**Note:** A single trajectory confirms these patterns, but further testing is needed to validate their universality.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance

**Observed Rules from Trajectory H03:**

1. **Button K1 (AB):**
   - **If AB is disconnected (no direct or indirect route):**  
     Add a track connecting **A** to another station (e.g., AC in step H03-1).  
   - **If AB is indirectly connected (via other stations):**  
     Remove a track connected to **B** (e.g., BD in step H03-2).  
   - **Untested:** Effects when AB is directly connected (no evidence in this trajectory).

2. **Button K2 (CD):**
   - **If CD is directly connected (direct track exists):**  
     Remove the CD track (step H03-3).  
   - **If CD is disconnected (no route between C and D):**  
     Add a track connecting **B** to **E** (BE in step H03-5).  
   - **Untested:** Effects when CD is indirectly connected (no evidence in this trajectory).

3. **Button K3 (BE):**
   - **If BE is disconnected (no route between B and E):**  
     Add a track connecting **D** to **E** (DE in step H03-4).  
   - **Untested:** Effects when BE is directly or indirectly connected (no evidence in this trajectory).

**Application Notes:**  
- These rules are derived from the observed transitions in H03.  
- The same button may have different effects depending on the pre-press relationship of its inspection pair.  
- **Unresolved Cases:** No evidence exists for direct or indirect relationships in the inspection pairs (e.g., AB direct, CD indirect, BE indirect).  

**Trajectory Evidence:**  
- H03-1: K1 (AB disconnected) → Add AC.  
- H03-2: K1 (AB indirect) → Remove BD.  
- H03-3: K2 (CD direct) → Remove CD.  
- H03-4: K3 (BE disconnected) → Add DE.  
- H03-5: K2 (CD disconnected) → Add BE.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):**
  - **Direct:** Adds **CE** (observed in H04 step 3).
  - **Indirect:** Removes **AC** (observed in H04 step 6).
  - **Disconnected:** Removes **BE** (observed in H04 step 7).
- **K2 (CD):**
  - **Direct:** Removes **CD** (observed in H04 step 1).
  - **Disconnected:** Adds **BE** (observed in H04 step 2).
  - **Indirect:** No change (observed in H04 step 5).
- **K3 (BE):**
  - **Direct:** Removes **AB** (observed in H04 step 4).

**Applicability:**
- Rules are triggered based on the **pre-press relationship** of the inspection pair (direct, indirect, disconnected).
- Edits target specific tracks (e.g., CE, AC, BE) depending on the button and relationship, even if unrelated to the inspection pair's stations.

**Unresolved Cases:**
- **K2 (CD):** No evidence for indirect relationship edits (no changes observed in H04 step 5).
- **K1 (AB):** No evidence for indirect or disconnected cases beyond H04 (limited data).

**Citations:**
- Trajectory **H04** steps 1–7 confirm the above rules for K1, K2, and K3.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance H05

**Rules Derived from Trajectory Observations:**

1. **K3 (BE):**  
   - If **BE is indirect** (no direct track, but connected via other stations), **add BE**.  
   - If **BE is direct** (track exists), **remove BE**.  
   - *Evidence:*  
     - Step 2: BE was indirect → added BE.  
     - Step 3: BE was direct → removed BE.  

2. **K2 (CD):**  
   - If **CD is direct** (track exists), **remove CD**.  
   - *Evidence:*  
     - Step 4: CD was direct → removed CD.  

3. **K1 (AB):**  
   - If **AB is direct** (track exists), **add CE**.  
   - *Evidence:*  
     - Step 1: AB was direct → added CE.  
     - *Note:* This rule is based on a single observation and remains untested for other relationships (e.g., indirect AB).  

**Unresolved Cases:**  
- **K1 (AB):** No data on how it behaves when AB is indirect.  
- **K2 (CD):** No data on how it behaves when CD is indirect.  

**Application:**  
- Use these rules to predict edits based on the pre-press relationship of the inspection pair. For example, if K3 is pressed and BE is indirect, add BE. If K2 is pressed and CD is direct, remove CD.  

**Trajectory ID:** H05.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Button Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H06:**

1. **K1 (AB):**  
   - **If AB is direct (track exists):** Add **CE**.  
     - *Evidence:* Step 1 (AB was direct → CE added).  
   - **If AB is disconnected (no track):** Remove **CE**.  
     - *Evidence:* Step 5 (AB was disconnected → CE removed).  

2. **K3 (BE):**  
   - **If BE is disconnected:** Add **BE**.  
     - *Evidence:* Step 2 (BE was disconnected → BE added).  
   - **If BE is direct (track exists):** Remove **BE**.  
     - *Evidence:* Step 3 (BE was direct → BE removed).  

3. **K2 (CD):**  
   - **If CD is direct (track exists):** Remove **CD**.  
     - *Evidence:* Step 4 (CD was direct → CD removed).  
   - **Unresolved:** No evidence for K2 when CD is disconnected.  

**Applicability:**  
- These rules apply when the inspection pair (AB, BE, CD) has a specific relationship (direct/disconnected) **before** the button press.  
- Edits target **other tracks** (e.g., CE for K1) rather than the inspection pair itself.  

**Unresolved Cases:**  
- K2’s behavior when CD is disconnected (no data).  
- K1’s behavior when AB is indirect (not tested in this trajectory).  

**Conclusion:**  
Pressing a button toggles tracks based on the **pre-press relationship** of its inspection pair. Direct relationships trigger removals (K3, K2) or additions (K1), while disconnected relationships trigger additions (K3) or removals (K1). Always verify the inspection pair’s state before applying the rule.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance

**Observed Rules for Button Actions:**

1. **K3 (BE inspection pair):**
   - **If relationship is disconnected (no path between B and E):**  
     Pressing K3 adds a track connecting E to another station (e.g., **DE** in trajectory H07, step 1).  
     *Evidence: H07 step 1 (before: no BE/DE; after: DE added).*
   - **If relationship is indirect (B-E connected via other stations):**  
     Pressing K3 adds the inspection pair’s track (**BE**).  
     *Evidence: H07 step 2 (before: indirect B-E via D; after: BE added).*
   - **If relationship is direct (BE already exists):**  
     Pressing K3 removes a track connected to B (e.g., **AB** in H07 step 4).  
     *Evidence: H07 step 4 (before: BE exists; after: AB removed). Note: This contradicts expected behavior for direct relationships (e.g., removing BE instead). Unconfirmed due to conflicting data.*

2. **K1 (AB inspection pair):**
   - **If relationship is indirect (A-B connected via C):**  
     Pressing K1 removes a track connected to B (e.g., **BD** in H07 step 5).  
     *Evidence: H07 step 5 (before: A-B indirect; after: BD removed). No clear pattern for target track.*

3. **K2 (CD inspection pair):**
   - **If relationship is indirect (C-D connected via B):**  
     Pressing K2 has no observed effect (no track added/removed).  
     *Evidence: H07 step 3 (before/after identical). Unclear; may require further testing.*

---

**Unresolved Cases:**
- **K3’s direct-relationship action** (step 4) removes AB instead of BE. This contradicts the expected toggle behavior for direct relationships (e.g., removing BE). Could be a data anomaly or an alternative rule (e.g., removing a track connected to the inspection pair’s station).
- **K2’s behavior** when the relationship is indirect remains undefined (no change in H07 step 3). Requires additional trajectories to confirm.

**Skill Summary:**  
Pressing a button toggles the inspection pair’s relationship by adding/removing tracks. For **K3 (BE)**, adding BE when indirect, and adding tracks connected to E when disconnected. For **K1 (AB)**, removing tracks connected to B when indirect. **K2 (CD)** behavior is unclear and requires further testing. Always verify direct/indirect/disconnected states before pressing.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill for Button K3

**Rule:**  
When the inspection pair **BE** is **disconnected**, pressing **K3** adds **DE**. When **BE** is **indirectly connected**, pressing **K3** adds **BE**. When **BE** is **directly connected**, pressing **K3** removes **BE**.  

**Applicability:**  
- This rule is supported by **trajectory H08**:
  - **Step 1:** Before the press, B and E are **disconnected** (no route exists). Pressing **K3** adds **DE**, connecting E to D.  
  - **Step 2:** Before the press, B and E are **indirectly connected** (via D). Pressing **K3** adds **BE**, creating a direct connection.  
  - **Step 4:** Before the press, B and E are **directly connected** (BE is present). Pressing **K3** removes **BE**, reverting to indirect connectivity.  

**Unresolved Cases:**  
- The target track for **disconnected** states (e.g., **DE** in step 1) is not explicitly determined by the inspection pair **BE** or a fixed pattern. This suggests **K3**'s edit may depend on other contextual factors (e.g., proximity to existing tracks), which are not fully resolved by the evidence.  

**Limitations:**  
- This rule applies only to **K3** in this instance. Other buttons (e.g., **K1**, **K2**) lack sufficient evidence to define consistent rules.  

**Citation:**  
- Trajectory **H08** (steps 1, 2, 4).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill: Button Actions Based on Inspection Pair Relationships

**Observed Rules:**
1. **When the inspection pair is disconnected**, the button adds a track that is part of the goal and connects to one of the inspection pair's stations.
   - Example: In trajectory H09, pressing **K3 (BE)** when B and E are disconnected adds **DE** (connecting E to D, a station not in the inspection pair but part of the goal).
   - Pressing **K2 (CD)** when C and D are disconnected adds **BE** (part of the goal, though unrelated to the inspection pair).
   - Pressing **K1 (AB)** when A and B are disconnected adds **AC** (connecting A to C, part of the goal).

2. **When the inspection pair is direct**, the button removes a track that is not part of the goal.
   - Example: In trajectory H09, pressing **K3 (BE)** when B and E are directly connected removes **AB** (not part of the goal).

**Unresolved Cases:**
- The exact selection of which non-inspection-pair track to add/remove is not fully determined by the inspection pair's relationship alone. The added tracks (e.g., DE, BE, AC) are all part of the goal, but the choice of which track to modify may depend on the current map state or other unobserved factors.

**Trajectory Evidence:**
- **H09**: Confirms the rule for disconnected inspection pairs (adding goal tracks) and direct pairs (removing non-goal tracks). No evidence of indirect relationships (where stations are connected via other stations) being tested in this instance.

**Applicability:**
- This rule applies to the provided trajectory and may generalize to similar states where the inspection pair's relationship dictates the addition/removal of goal-relevant tracks. However, further data is needed to confirm consistency across different map states.
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Button K2 Removes CD When Direct

**Supported Rules:**
- **K2 (CD)**: When the relationship between C and D is **direct** (i.e., the CD track exists), pressing K2 **removes** the CD track. This is confirmed in **H10-step1**, where CD was present and removed after pressing K2.

**Unresolved Cases:**
- **K2 (CD)**: When the relationship between C and D is **disconnected** (no direct or indirect path), pressing K2 may add a track not directly related to CD (e.g., BE in H10-step3). This suggests a potential rule but lacks sufficient evidence to confirm it as a general rule.  
- **K3 (BE)**: When B and E are disconnected, pressing K3 added **DE** instead of BE (H10-step2). This deviates from the expected behavior of adding the inspection pair’s track (BE) and requires further investigation.  
- **K1 (AB)**: When AB is direct, pressing K1 added **CE** (H10-step4), not removing AB. This contradicts the expected behavior of removing the inspection pair’s track (AB) and remains unexplained.

**Observations:**
- **H10-step1**: Confirms K2 removes CD when direct.  
- **H10-step3**: Suggests K2 may add BE when C and D are disconnected, but this is speculative.  
- **H10-step2 and H10-step4**: Highlight inconsistencies in K3 and K1 behavior, indicating the need for more data to validate rules.  

**Conclusion:**  
The only confirmed rule is that **K2 removes CD when C and D are directly connected**. Other actions require further evidence to establish consistent rules.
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

<trajectory_skill id="H12">


```markdown
# Provisional Skill for Button Actions

**Observed Rules:**

- **K3 (BE):**
  - When **B-E is disconnected** (no track or path), **add DE** (e.g., step H12-1).
  - When **B-E is indirect** (connected via other stations), **add BE** (e.g., step H12-3).
  - When **B-E is direct** (track BE exists), **remove BE** (e.g., step H12-6).

**Unresolved Cases:**
- **K1 (AB)** and **K2 (CD)** show inconsistent edits (e.g., K1 adds CE when AB is direct, removes BD when AB is indirect; K2 removes CD when CD is direct, removes AD when CD is indirect). These may depend on other factors not captured by the inspection pair's relationship alone.
- The rule for K3 is strongly supported by 3 steps (H12-1, H12-3, H12-6), but other buttons lack clear patterns.

**Application:**
- For **K3**, always check the B-E relationship before pressing. If disconnected, add DE; if indirect, add BE; if direct, remove BE.
- For **K1** and **K2**, further data is needed to confirm consistent rules.
```

**Evidence:**  
- **H12-1:** K3 (BE) when disconnected → add DE.  
- **H12-3:** K3 (BE) when indirect → add BE.  
- **H12-6:** K3 (BE) when direct → remove BE.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Button Press Effects on Track Map

**Supported Rules:**
- **K2 (CD):** When the inspection pair **CD** is **directly connected** (i.e., a track exists between C and D), pressing **K2** **removes the CD track**. This is confirmed in **step H13-5**, where CD was present and was removed after pressing K2.

**Unresolved Cases:**
- **K1 (AB):** No consistent rule is established. Pressing K1 when AB is **direct** (e.g., step H13-2) added **CE**, and when AB is **indirect** (e.g., step H13-6), it removed **AD** and **BD**. These effects are untested and may depend on other factors.
- **K3 (BE):** Effects are inconsistent. When BE is **disconnected** (step H13-1), pressing K3 added **DE**. When BE is **direct** (steps H13-3, H13-4), pressing K3 removed **AB**. This suggests no clear rule, and further data is needed.

**Observations:**
- Only **K2** has a confirmed rule based on the trajectory. Other buttons require more evidence to determine their behavior.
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

<trajectory_skill id="H15">


### Provisional Skill for Trajectory H15

**Observations:**
- **K1 (AB):**  
  - When **disconnected** (A and B isolated), pressing K1 **adds AC**, creating an indirect path via C.  
  - When **indirect** (A–C–B), pressing K1 **removes BD** (unrelated to A–B connectivity).  
  - *Uncertain*: Whether removing BD is a consistent rule for indirect relationships.  

- **K2 (CD):**  
  - When **disconnected** (C and D isolated), pressing K2 **adds BE**, enabling an indirect path via B–E–D.  
  - When **indirect** (C–B–D), pressing K2 **removes AD** (unrelated to C–D connectivity).  
  - *Uncertain*: Whether removing AD is a consistent rule for indirect relationships.  

- **K3 (BE):**  
  - When **disconnected** (B and E isolated), pressing K3 **adds DE**, enabling an indirect path via D.  
  - *No evidence* for indirect or disconnected relationships in this trajectory.  

**Supported Rules:**  
- **Disconnection → Addition:**  
  - If the inspection pair is **disconnected**, pressing the button **adds a track** that connects one station in the pair to another, creating an indirect route.  
  - Example: K1 adds AC (A–C–B), K2 adds BE (C–B–E–D), K3 adds DE (B–D–E).  

**Unresolved Cases:**  
- **Indirect Relationships:**  
  - Actions (e.g., removing BD or AD) do not consistently align with the inspection pair’s indirect connectivity. These effects are **untested** and **not ruled out**.  

**Trajectory Evidence:**  
- H15: K1 (disconnected → AC added), K2 (disconnected → BE added), K3 (disconnected → DE added).  

**Conclusion:**  
Pressing a button when the inspection pair is **disconnected** adds a track to create an indirect connection. Effects on **indirect** relationships remain unverified in this data.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Instance H16

**Rules Established by Trajectory H16:**
- **K1 (AB):**
  - **Direct**: Remove track AB.
  - **Indirect**: Remove a track in the indirect path (e.g., BD in step 2).
  - **Disconnected**: Add a track connected to one of the stations (e.g., AC in step 4).
- **K2 (CD):**
  - **Direct**: Remove track CD (step 1).
  - **Indirect**: Remove a track in the indirect path (e.g., AD in step 5).
  - **Disconnected**: Add track BE (step 6).
- **K3 (BE):**
  - **Disconnected**: Add track DE (step 3).

**Applicability:**
- These rules are derived from observed transitions in trajectory H16. For example, K2 consistently removes CD when direct, AD when indirect, and adds BE when disconnected. K1 and K3 follow similar logic based on their inspection pairs' relationships.

**Unresolved Cases:**
- No evidence is provided for K1 or K2 when their inspection pairs are **direct** or **indirect** in different configurations (e.g., K1 with AB indirect but a different indirect path). These remain untested possibilities.  
- K3’s behavior is only observed for **disconnected** BE; its effect on other relationships (e.g., direct or indirect) is unknown.

**Cited Trajectory:**
- **H16**: Steps 1–6 confirm the above rules for K1, K2, and K3.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance H17

**Rule Table Inference:**

- **K2 (CD):**  
  - *Direct relationship (CD present)* → **Remove CD** (Step 2).  
  - *Indirect relationship (path exists via A)* → **Remove AD** (Step 3).  

- **K3 (BE):**  
  - *Disconnected relationship (no path to E)* → **Add DE** (Step 1).  

- **K1 (AB):**  
  - *Disconnected relationship (no path to A)* → **Add AC** (Step 7).  

**Applicability:**  
- The rules apply when the inspection pair’s relationship (direct/indirect/disconnected) is determined before the button press.  
- **K2** toggles tracks in the C-D path (removes CD when direct, removes AD when indirect).  
- **K3** and **K1** add tracks to connect isolated stations (E to D, A to C) when the relationship is disconnected.  

**Unresolved Cases:**  
- No evidence for **K3** when the relationship is direct or indirect.  
- No evidence for **K1** when the relationship is direct or indirect.  
- **K2**’s behavior (e.g., adding CD when disconnected) is untested.  

**Trajectory Support:**  
- **H17 Steps 1, 2, 3, 7** confirm the above rules.  
- **Step 4** (K2 adds BE when CD is disconnected) is inconsistent with current rules but may reflect a different scenario (e.g., alternative paths).  

**Conclusion:**  
Pressing **K2** removes CD when direct or AD when indirect. **K3** adds DE when BE is disconnected. **K1** adds AC when AB is disconnected. These rules are supported by observed steps but require further validation for completeness.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Button Actions

**Observed Rules and Applicability:**

1. **K1 (AB inspection pair):**
   - **Direct (AB exists):** Add **CE** (e.g., step 4 of H18).
   - **Disconnected (no AB and no path between A/B):** Add **AC** (e.g., step 7 of H18).

2. **K3 (BE inspection pair):**
   - **Direct (BE exists):** Remove **BE** (e.g., step 5 of H18).
   - **Disconnected (no BE and no path between B/E):** Add **DE** (e.g., step 2 of H18).

3. **K2 (CD inspection pair):**
   - **Direct (CD exists):** Remove **CD** (e.g., step 1 of H18).
   - **Disconnected (no CD and no path between C/D):** Add **BE** (e.g., step 3 of H18).
   - **Indirect (C/D connected via other stations):** *Unresolved case*—in step 6 of H18, pressing K2 removed **AD** when C/D were indirectly connected via C-E-D, which does not align with prior K2 rules. This requires further testing to confirm if it’s an exception or a new pattern.

**Unresolved Case:**  
The action for K2 when the inspection pair (CD) is indirectly connected (step 6 of H18) removes **AD**, which is not part of the CD pair. This contradicts the established K2 rules and may indicate an untested possibility or an error in the trajectory. Further evidence is needed to determine if this is a consistent rule or an outlier.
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