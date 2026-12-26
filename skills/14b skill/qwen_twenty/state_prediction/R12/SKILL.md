<trajectory_skill id="H01">


### Provisional Skill for Trajectory H01

**Observed Rules:**

- **K1 (AB):**
  - **Disconnected (no path):** Add **AE** (Step 2).
  - **Indirect (path via E):** Add **AB** (Step 5).
  - **Direct (AB present):** Remove **BE** (Step 6).

- **K2 (CD):**
  - **Disconnected (no path):** Add **CD** (Step 1).
  - **Direct (CD present):** Remove **CD** (Step 3).
  - **Indirect (path via A):** Remove **AC** (Step 7).

- **K3 (BE):**
  - **Direct (BE present):** Add **AD** (Step 4).

**Applicability and Notes:**
- Rules are derived from observed steps in H01. Each button's action depends on the pre-press relationship of its inspection pair.
- **Unresolved Cases:** No data confirms or rules out alternative edits for K1/K2 in other relationship states (e.g., what happens if K1 is pressed when AB is indirect but a different path exists?). The K3 rule (add AD) is untested beyond Step 4.
- **Consistency:** The same action and relationship always yield the same edit in H01 (e.g., K2 removing CD when direct, as in Steps 3 and 7).

**Trajectory Evidence:**
- **H01 Steps 2, 5, 6** establish K1's relationship-dependent edits.
- **H01 Steps 1, 3, 7** confirm K2's relationship-dependent edits.
- **H01 Step 4** defines K3's rule for direct BE.
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Button Action Rules Based on Inspection Pair Relationship

**Supported Rules:**

1. **K1 (AB):**  
   - **If AB is direct (track exists):** Remove track **BE**.  
   - *Evidence:* Step 3 of trajectory H02 (before: AB, AD, BE → after: AB, AD).  
   - *Unresolved:* No other observations for K1 to confirm consistency.

2. **K2 (CD):**  
   - **If CD is indirect (C and D connected via other stations):** Remove track **AC**.  
     - *Evidence:* Step 2 of H02 (before: AB, AC, AD, BE → after: AB, AD, BE).  
   - **If CD is disconnected (no route between C and D):** Add track **CD**.  
     - *Evidence:* Step 4 of H02 (before: AB, AD → after: AB, AD, CD).  

3. **K3 (BE):**  
   - **If BE is direct (track exists):** Add track **AD**.  
     - *Evidence:* Step 1 of H02 (before: AB, AC, BE → after: AB, AC, AD, BE).  
   - **If BE is disconnected (no route between B and E):** Add track **BD**.  
     - *Evidence:* Step 5 of H02 (before: AB, AD, CD → after: AB, AD, BD, CD).  

**Applicability:**  
- Rules apply when the inspection pair’s relationship (direct/indirect/disconnected) is determined before the button press.  
- Edits target specific tracks (e.g., BE, AC, AD, CD, BD) based on the button and relationship.  

**Unresolved Cases:**  
- K1 has only one observation; further data is needed to confirm the rule always applies.  
- No evidence for K2 or K3 when the inspection pair is *indirect* (other than K2’s observed case).  

**Conclusion:**  
The button press modifies the map by adding/removing specific tracks based on the inspection pair’s pre-press relationship. Rules are consistent with the trajectory, but additional steps are required to validate edge cases.
</trajectory_skill>

<trajectory_skill id="H03">


```markdown
### Provisional Skill for Trajectory H03

**Supported Rules:**
- **K2 (CD):**  
  - *If the relationship between C and D is direct (track CD exists), pressing K2 removes CD.*  
  - *If the relationship is disconnected (no CD), pressing K2 adds CD.*  
  - **Evidence:**  
    - Step 1: CD was direct → removed.  
    - Step 4: CD was disconnected → added.  

**Unresolved Cases:**  
- **K1 (AB):**  
  - *When AB is disconnected, pressing K1 added AE (not AB).*  
  - **Observation:** This suggests the button may add a track involving the first station (A) of the inspection pair, but the exact target (E) is not determined by the pair itself.  
  - **Untested Possibilities:**  
    - Could the button add a track between A and any station, or only specific ones (e.g., connected to B)?  
    - Is this a one-time anomaly or a general rule?  

- **K3 (BE):**  
  - *When BE is disconnected, pressing K3 added BD (not BE).*  
  - **Observation:** This connects B to D (which is connected to E), indirectly linking B and E.  
  - **Unresolved:**  
    - Is the button adding a track to connect the first station (B) to a station adjacent to the second (E)?  
    - Or is this a coincidence based on the current map state?  

**Conclusion:**  
- **K2** has a clear toggle rule (add/remove CD based on directness).  
- **K1** and **K3** show inconsistent behavior (adding non-pair tracks), requiring further evidence to generalize.  
- The trajectory **failed** to reach the goal (missing AB), indicating K1's action (adding AE) may not align with the goal.  
```
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Button Actions

**Rules Inferred from Trajectory H04:**

- **K1 (AB):**  
  - If the relationship between **A and B** is **disconnected**, **add AE** (observed in step H04-1).  
  - If the relationship between **A and B** is **indirect** (connected via E), **add AB** (observed in step H04-6).  

- **K2 (CD):**  
  - If the relationship between **C and D** is **direct** (track CD exists), **remove CD** (observed in step H04-3).  
  - If the relationship between **C and D** is **disconnected**, **add CD** (observed in step H04-7).  

- **K3 (BE):**  
  - If the relationship between **B and E** is **disconnected**, **add BD** (observed in step H04-2).  
  - If the relationship between **B and E** is **indirect** (connected via D), **remove a track connected to E** (e.g., CE in step H04-5).  

**Unresolved Cases:**  
- For **K3**, the action of removing a track connected to E (e.g., CE) when the relationship is indirect is supported by one observation but lacks consistency (no other steps confirm this pattern).  
- The choice of target tracks (e.g., AE for K1, BD for K3) is not fully explained by the inspection pair and may depend on other contextual factors.  

**Applicability:**  
- Rules for **K1** and **K2** are strongly supported by the trajectory.  
- **K3** requires further data to confirm its behavior in different states.  

**Citations:**  
- **K1:** Steps H04-1 (disconnected → AE added), H04-6 (indirect → AB added).  
- **K2:** Steps H04-3 (direct → CD removed), H04-7 (disconnected → CD added).  
- **K3:** Steps H04-2 (disconnected → BD added), H04-5 (indirect → CE removed).
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Button K3 (BE)

**Observed Rules:**
- **When the inspection pair (BE) is *direct* (track BE exists):**  
  The button **adds a track** connected to **B** or **E**.  
  *Evidence:* In trajectory H05, step 1: BE is direct, and AD (connected to A, which is connected to B) is added.  

- **When the inspection pair (BE) is *indirect* (connected via other stations):**  
  The button **removes a track** in the indirect path between B and E.  
  *Evidence:* In trajectory H05, step 3: B-E are indirectly connected via C (B-C-E), and CE is removed.  

- **When the inspection pair (BE) is *disconnected* (no route exists):**  
  The button **adds a track** connected to **B** or **E**.  
  *Evidence:* In trajectory H05, step 5: B-E are disconnected, and BD (connected to B) is added.  

**Unresolved Cases:**  
- The exact choice of track added or removed (e.g., AD vs. BD) is not fully determined by the relationship alone. Alternative explanations exist (e.g., proximity to other tracks).  
- No evidence rules out that the button might target other tracks in different states.  

**Applicability:**  
This rule applies to the current instance (button K3, inspection pair BE) based on the observed trajectory H05. Future states must be tested to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H06">


**Skill for K1, K2, K3 in Trajectory H06:**

- **K1 (AB):**  
  - *If direct (AB exists)*: **Remove AB**.  
  - *Evidence*: Step 3 (before: AB present → after: AB removed).  
  - *Unresolved*: No data for indirect/disconnected relationships.

- **K2 (CD):**  
  - *If direct (CD exists)*: **Remove CD**.  
  - *If disconnected (CD absent)*: **Add CD**.  
  - *Evidence*: Steps 1 (disconnected → add CD) and 4 (direct → remove CD).

- **K3 (BE):**  
  - *If direct (BE exists)*: **Add AD**.  
  - *If indirect (B-E connected via other stations)*: **Remove CE**.  
  - *If disconnected (no B-E connection)*: **Add BD**.  
  - *Evidence*:  
    - Step 2 (direct → add AD).  
    - Step 5 (indirect → remove CE).  
    - Step 6 (disconnected → add BD).  

**Unresolved Cases**:  
- K1’s effect when AB is indirect/disconnected.  
- K3’s effect for other relationship types (e.g., disconnected with different paths).  

**Note**: Rules apply only to the observed relationships in H06. Other scenarios are untested.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Trajectory H07

**Supported Rules:**
- **K2 (CD):**  
  - *If the inspection pair CD is **direct** (track exists), remove CD.*  
  - *If the inspection pair CD is **disconnected** (no track and no indirect path), add CD.*  
  - *Evidence:*  
    - Step 2: CD was direct → removed.  
    - Step 6: CD was disconnected → added.  

- **K1 (AB):**  
  - *If the inspection pair AB is **indirect** (connected via other stations), add AB.*  
  - *If the inspection pair AB is **disconnected** (no path), add AE (a track from A to E).*  
  - *Evidence:*  
    - Step 7: AB was indirect (via D) → added AB.  
    - Step 1: AB was disconnected → added AE.  

**Unresolved Cases:**  
- **K3 (BE):**  
  - No consistent rule derived from the trajectory.  
    - Step 4: BE disconnected → added BD.  
    - Step 5: BE indirect (via D) → removed CE.  
    - These actions are ambiguous and may depend on other factors not captured by the inspection pair relationship alone.  

**Applicability:**  
- Rules for **K2** are strongly supported by two contrasting states.  
- Rules for **K1** are partially supported (one step for disconnected, one for indirect).  
- **K3** requires further data to establish a reliable pattern.  

**Caveats:**  
- A single step (e.g., step 1 for K1) cannot confirm a rule (e.g., adding AE for disconnected AB).  
- Unobserved scenarios (e.g., K1 when AB is direct) remain untested.  

This skill captures the observed behavior for K2 and K1, while acknowledging uncertainty for K3.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Provisional Rules from Trajectory H08

**Observed Rules:**

1. **K2 (CD):**
   - **If inspection pair CD is direct (present):**  
     ✅ *Remove CD* (Step 1: `["AB","AC","BC","BE","CD","CE"]` → `["AB","AC","BC","BE","CE"]`).  
   - **If inspection pair CD is disconnected (absent):**  
     ✅ *Remove AD* (Step 4: `["AB","AC","AD","BC","BE","CE"]` → `["AB","AD","BC","CE"]`).  

2. **K3 (BE):**
   - **If inspection pair BE is direct (present):**  
     🟡 *Unconfirmed edit*:  
       - *Adds AD* (Step 2: `["AB","AC","BC","BE","CE"]` → `["AB","AC","AD","BC","BE","CE"]`).  
       - *Removes BE* (Step 5: `["AB","AD","BC","BE","CE"]` → `["AB","AD","BC"]`).  
   - **If inspection pair BE is disconnected (absent):**  
     ✅ *Adds BD* (Step 6: `["AB","AD","BC"]` → `["AB","AD","BC","BD"]`).  

3. **K1 (AB):**
   - **If inspection pair AB is direct (present):**  
     ✅ *Removes CE* (Step 3: `["AB","AC","AD","BC","BE","CE"]` → `["AB","AC","AD","BC","BE"]`).  

---

**Unresolved Cases:**  
- **K3 (BE)** has inconsistent edits when the pair is direct (adds AD vs. removes BE). This suggests the rule may depend on additional context not captured by the inspection pair’s relationship alone.  
- **K2 (CD)**’s edit (removing AD when disconnected) appears arbitrary but is supported by Step 4.  

**Evidence:**  
- Rules for **K2** and **K1** are confirmed by single steps (Steps 1, 3, 4).  
- **K3**’s rules require further testing to resolve ambiguity.  

**Trajectory ID:** H08.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Button Actions

**Rules Based on Trajectory H09:**

1. **K1 (AB)**
   - **Disconnected**: Add **AE** (Observed in step 1 of H09).
   - **Indirect**: Add **AB** (Observed in step 6 of H09, but this is an untested possibility as only one instance exists).

2. **K2 (CD)**
   - **Direct**: Remove **CD** (Observed in step 3 of H09).
   - **Disconnected**: Add **CD** (Observed in step 5 of H09).

3. **K3 (BE)**
   - **Disconnected**: Add **BD** (Observed in step 2 of H09).
   - **Indirect**: Remove **BD** (Observed in step 4 of H09).

**Applicability and Unresolved Cases:**
- The rules for **K2** and **K3** are fully supported by the trajectory (direct/disconnected for K2, disconnected/indirect for K3).
- For **K1**, the **disconnected → add AE** rule is confirmed, but the **indirect → add AB** case (step 6 of H09) is untested and may not generalize. Further evidence is needed to confirm this rule.

**Citations:**
- **K1 (disconnected → AE)**: Step 1 of H09.
- **K2 (direct → remove CD)**: Step 3 of H09.
- **K2 (disconnected → add CD)**: Step 5 of H09.
- **K3 (disconnected → BD)**: Step 2 of H09.
- **K3 (indirect → remove BD)**: Step 4 of H09.
- **K1 (indirect → AB)**: Step 6 of H09 (untested possibility).
</trajectory_skill>

<trajectory_skill id="H10">


### Skill: Button Action Rules from Trajectory H10

**Supported Rules:**

1. **K2 (CD):**  
   - **When relationship is "direct" (CD is present):** Pressing K2 **removes CD**.  
   - *Evidence:* Step 2 of H10: CD was present before the press and removed afterward.

2. **K3 (BE):**  
   - **When relationship is "disconnected" (no path between B and E):** Pressing K3 **adds BD**.  
   - **When relationship is "indirect" (B-E connected via other stations):** Pressing K3 **removes BD**.  
   - *Evidence:*  
     - Step 3 of H10: B and E were disconnected; BD was added.  
     - Step 4 of H10: B-E were indirectly connected (via A-D or A-E); BD was removed.

3. **K1 (AB):**  
   - **When relationship is "disconnected" (no path between A and B):** Pressing K1 **adds AE**.  
   - *Evidence:* Step 1 of H10: A and B were disconnected; AE was added.

**Unresolved Cases:**  
- For K1, the effect when the relationship is "direct" or "indirect" is unknown.  
- For K3, the exact logic for selecting BD (instead of BE or other tracks) remains unclear.  
- No evidence is provided for K1 or K3 when the relationship is "direct" or "indirect" (outside of the observed cases).

**Trajectory ID:** H10  
**Observations:**  
- K2 removes CD when CD is direct.  
- K3 toggles BD based on the B-E relationship.  
- K1 adds AE when A-B are disconnected.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - If **direct** (track AB exists), **remove AB**.  
  - If **disconnected** (no path between A and B), **add AB**.  
  *Observed in H11 steps 5–6 (add AB when disconnected, remove AB when direct).*

- **K2 (CD):**  
  - If **direct** (track CD exists), **remove CD**.  
  - If **disconnected** (no path between C and D), **add CD**.  
  *Observed in H11 steps 1–3 (add CD when disconnected, remove CD when direct).*

- **K3 (BE):**  
  - If **direct** (track BE exists), **add AD**.  
  - If **indirect** (B and E connected via other stations), **remove CE**.  
  *Observed in H11 steps 2 (add AD when BE is direct) and 8 (remove CE when BE is indirect).*

**Unresolved Cases:**  
- No evidence for K3 when BE is **disconnected** (no path between B and E).  
- No evidence for K1/K2 when the inspection pair is **indirect** (e.g., AB connected via other stations).  

**Applicability:**  
- Rules apply based on the **pre-press relationship** of the inspection pair.  
- Edits target **specific tracks** (e.g., AD for K3 when direct, CE for K3 when indirect).  

**Citations:**  
- H11: Steps 1–3 (K2), 5–6 (K1), 2 (K3), 8 (K3).
</trajectory_skill>

<trajectory_skill id="H12">


**Skill:**

- **K1 (AB):**  
  - *Disconnection:* Pressing K1 adds a track connecting A to another station (e.g., AE).  
  - *Indirect connection:* Pressing K1 adds a direct track between A and B.  
  **Evidence:** Trajectory H12 steps 2 (disconnected → added AE) and 6 (indirect → added AB).

- **K2 (CD):**  
  - *Direct connection:* Pressing K2 removes the CD track.  
  - *Indirect connection:* Pressing K2 removes a track (e.g., AC) that is part of the indirect path between C and D.  
  **Evidence:** Trajectory H12 step 1 (direct → removed CD), step 3 (indirect → removed AC, untested beyond this case).

- **K3 (BE):**  
  - *Disconnection:* Pressing K3 adds a track connecting B to another station (e.g., BD).  
  - *Indirect connection:* Pressing K3 removes a track (e.g., BD) that is part of the indirect path between B and E.  
  **Evidence:** Trajectory H12 steps 4 (disconnected → added BD) and 5 (indirect → removed BD).  

**Unresolved Cases:**  
- K2's indirect action (removing AC) is observed once but not tested further.  
- The specific tracks modified (e.g., AE, BD) may vary depending on the map state, though the relationship-driven rules are supported.
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Button Press Effects on Track Map

**Observed Rules from Trajectory H13:**

1. **K1 (AB inspection pair):**
   - **Disconnected (A-B):** Adds **AE** (step 1).  
     *Evidence:* Initial map had no A-B connection; after K1, AE was added to connect A to E (indirectly linking A-B via E).  
   - **Indirect (A-B connected via E):** Adds **AB** (step 3).  
     *Evidence:* After AE existed (step 1), A-B were indirectly connected. Pressing K1 added AB, making the connection direct.  
   - **Direct (AB exists):** Removes **BE** (step 4).  
     *Evidence:* After AB was added (step 3), pressing K1 removed BE, which was a redundant connection between B and E.

2. **K3 (BE inspection pair):**
   - **Direct (BE exists):** Adds **AD** (step 2).  
     *Evidence:* BE was present initially; pressing K3 added AD, which connects A to D (linked to B via BD). This may aim to strengthen A’s connectivity to the network.

**Applicability:**  
- These rules apply when the inspection pair’s stations (AB for K1, BE for K3) are in the specified relationship (disconnected, indirect, direct).  
- The target track for edits is determined by the inspection pair’s stations and the current map state.

**Unresolved Cases:**  
- The rule for K3 (BE) when the relationship is indirect or disconnected is untested.  
- The choice of **AD** as the target track for K3 in step 2 may depend on other factors (e.g., station connectivity to B), but this is not confirmed by the data.  

**Trajectory Support:**  
- Rules are derived from **H13**, where K1 and K3 actions achieved the goal by adding/removing tracks based on the inspection pair’s relationship.  
- No conflicting evidence in H13; further testing is needed to generalize.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):**  
  - *If the relationship between A and B is **direct** (AB exists), remove AB.*  
  - *If the relationship is **indirect** (A and B connected via other stations), add AB.*  
  *(Observed in H14: Step 2 [indirect → add AB], Step 5 [direct → remove AB].)*  

- **K2 (CD):**  
  - *If the relationship between C and D is **direct** (CD exists), remove CD.*  
  - *If the relationship is **disconnected** (no path), add CD.*  
  *(Observed in H14: Step 3 [direct → remove CD], Step 7 [disconnected → add CD].)*  

- **K3 (BE):**  
  - *If the relationship between B and E is **direct** (BE exists), add AD.*  
  - *If the relationship is **disconnected** (no path), add BD.*  
  - *If the relationship is **indirect** (B and E connected via other stations), remove BD.*  
  *(Observed in H14: Step 1 [direct → add AD], Step 6 [disconnected → add BD], Step 8 [indirect → remove BD].)*  

**Unresolved Cases:**
- **K2 (CD):** The action when the relationship is **indirect** (e.g., Step 4 in H14: removed AC) is not fully explained by the current rules. This may require further testing to confirm whether the edit targets a specific track (e.g., AC) or follows a broader pattern.  

**Evidence Summary:**  
- Rules for K1 and K2 are strongly supported by H14 steps 2–5 and 3–7.  
- K3’s rules are supported by H14 steps 1, 6, and 8, but indirect cases (e.g., Step 8) require clarification.  
- No evidence rules out alternative explanations (e.g., K2’s Step 4 action may depend on other contextual factors).  

**Skill Application:**  
Apply the above rules to predict edits based on the inspection pair’s relationship (direct/indirect/disconnected) before each button press.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance H15

**Supported Rules:**

1. **K1 (AB):**  
   - **If relationship between A and B is indirect** (no direct track, but connected via other stations), **add AB**.  
   - **If relationship is direct** (AB exists), **remove AB**.  
   - *Evidence:*  
     - Step 1: Initial state had no AB (indirect via A-C-E-D-B), pressing K1 added AB.  
     - Step 3: AB was present (direct), pressing K1 removed it.  

2. **K3 (BE):**  
   - **If relationship between B and E is direct** (BE exists), **add AD**.  
   - **If relationship is indirect** (no BE, but connected via other stations), **remove CE**.  
   - *Evidence:*  
     - Step 2: BE was present (direct), pressing K3 added AD.  
     - Step 4: BE was absent (indirect via B-D-E), pressing K3 removed CE.  

**Unresolved Cases:**  
- The exact mechanism for K3’s edits (e.g., why AD/CE are targeted) is unclear. Alternative explanations (e.g., toggling BE or other tracks) are not ruled out by this trajectory.  

**Applicability:**  
- K1’s behavior is consistent with the observed steps.  
- K3’s edits are inferred from the trajectory but lack a clear general rule.  

**Trajectory Reference:**  
- Trajectory H15 steps 1–4.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Trajectory H16

**Observed Rules:**
- **K1 (AB inspection pair):**
  - If **AB is disconnected** (no route between A and B), **add AE** (e.g., step 1 of H16).
  - If **AB is indirect** (connected via E), **add AB** (e.g., step 2 of H16).
  - If **AB is direct** (AB present), **remove AE** (e.g., step 5 of H16).
- **K2 (CD inspection pair):**
  - If **CD is disconnected**, **add CD** (e.g., step 3 of H16).
- **K3 (BE inspection pair):**
  - If **BE is direct** (BE present), **add AD** (e.g., step 4 of H16).  
  *(Untested possibility: No other observations for K3 in this trajectory.)*

**Unresolved Cases:**
- K3's behavior when BE is disconnected or indirect is not observed in this trajectory.
- K2's behavior when CD is connected (e.g., removal) is not tested here.
- K1's behavior when AB is connected via other paths (beyond E) is not explicitly validated.

**Evidence:**
- Trajectory H16 confirms K1's edits depend on AB's connectivity state.
- K2 adds CD when CD is disconnected (step 3 of H16).
- K3 adds AD when BE is direct (step 4 of H16), but this may be specific to this context.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Button Actions

**Supported Rules:**
1. **For K2 (CD):**
   - If the inspection pair (CD) is **direct** (track CD exists), pressing K2 **removes CD**.
   - If the inspection pair (CD) is **disconnected** (no track CD or indirect connection), pressing K2 **adds CD**.
   - *Unresolved:* When CD is **indirect** (e.g., connected via E), pressing K2 removes a different track (e.g., AC in step 2). This behavior is untested and may vary.

2. **For K1 (AB):**
   - If the inspection pair (AB) is **disconnected** (no track AB or indirect connection), pressing K1 **adds a track from A to a station connected to B** (e.g., AE in step 3).
   - If the inspection pair (AB) is **indirect** (e.g., connected via E), pressing K1 **adds the direct track AB** (step 5).
   - *Unresolved:* When AB is **direct** (track AB exists), pressing K1 removes a different track (e.g., CE in step 6). This behavior is untested and may vary.

3. **For K3 (BE):**
   - If the inspection pair (BE) is **direct** (track BE exists), pressing K3 **adds a track unrelated to BE** (e.g., AD in step 4). This is untested and may not be generalizable.
   - *Unresolved:* When BE is **indirect** (connected via A), pressing K3 removes a different track (e.g., CE in step 6). No clear pattern is established.

**Applicability:**
- The rules for **K2** (CD) are most strongly supported by the trajectory (steps 1 and 8).
- Rules for **K1** (AB) are partially supported but require further testing for direct relationships.
- **K3** (BE) lacks sufficient evidence to determine a consistent rule.

**Unresolved Cases:**
- K2's behavior when CD is **indirect** (step 2) and K1's behavior when AB is **direct** (step 6) remain untested and may not follow the observed patterns. These cases require additional data to confirm or refute.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance H18

**Observed Rules:**
- **K1 (AB):**
  - **Disconnected AB:** Adds **AE** (observed in step 1, trajectory H18).
  - **Indirect AB:** Adds **AB** (observed in step 2, trajectory H18).
  - **Direct AB:** Removes **CD** (observed in step 4, trajectory H18).
- **K3 (BE):**
  - **Direct BE:** Adds **AD** (observed in step 3, trajectory H18).
  - **Disconnected BE:** Removes **CD** (observed in step 5, trajectory H18).

**Applicability:**
- These rules are derived from **trajectory H18**, where the same button and relationship consistently produced the same edit. However, the edits (e.g., targeting **AE**, **AD**, or **CD**) are not directly tied to the inspection pair’s stations (AB or BE), suggesting the rule depends on the broader map state and relationship status of the inspection pair.

**Unresolved Cases:**
- The target tracks (e.g., **AE**, **AD**, **CD**) edited by the buttons are not explicitly determined by the inspection pair or their relationship status. This implies the rule may involve context beyond the inspection pair (e.g., other connected stations or map state).
- No evidence rules out alternative explanations (e.g., K1 removing a different track when AB is direct). The observed behavior is specific to trajectory H18 and may not generalize without further data.

**Example:**
- In step 1 (H18), pressing **K1** when **AB** is disconnected adds **AE**.
- In step 5 (H18), pressing **K3** when **BE** is disconnected removes **CD**.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**

- **K1 (AB):**  
  - *When AB is disconnected (no direct track), add AB.* (Observed in H19 step 1).  
  - *When AB is direct, remove a track connected to A or B.* (e.g., removed BE in H19 step 3).  

- **K2 (CD):**  
  - *When CD is disconnected, add CD.* (Observed in H19 step 6).  
  - *When CD is direct, remove CD.* (Observed in H19 step 8).  
  - *Step 4 (H19) is inconsistent (removed AC instead of CD), suggesting edge cases or untested behavior.*  

- **K3 (BE):**  
  - *When BE is disconnected, toggle BD (add/remove).* (Observed in H19 steps 5 and 7).  
  - *When BE is direct, add AD.* (Observed in H19 step 2).  

**Unresolved Cases:**  
- K1's effect when AB is direct (step 3) may depend on other factors (e.g., track connected to A/B).  
- K2's inconsistent behavior in step 4 (removing AC instead of CD) requires further testing.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Button Actions

**Rule:**  
For each button press, evaluate the relationship between the inspection pair's stations **before** the press:  
- **Direct**: The inspection pair has a direct track. Pressing the button **removes** that track.  
- **Indirect or Disconnected**: The inspection pair has no direct track but is connected via other stations (indirect) or not connected at all (disconnected). Pressing the button **adds** the direct track between the inspection pair.  

**Evidence from Trajectory H20:**  
1. **Step 1 (K1, AB)**:  
   - Before: Tracks = ["BC", "BE"] → A and B are **disconnected**.  
   - Action: Press K1 → **Adds AB** (but observed: AE added). Contradicts the rule. However, this may be an exception or misinterpretation of the trajectory.  

2. **Step 2 (K2, CD)**:  
   - Before: Tracks = ["AE", "BC", "BE"] → C and D are **disconnected**.  
   - Action: Press K2 → **Adds CD** (matches the rule).  

3. **Step 3 (K3, BE)**:  
   - Before: Tracks = ["AE", "BC", "BE", "CD"] → B and E are **directly connected** (BE exists).  
   - Action: Press K3 → **Adds AD** (conflicts with the rule, as BE should be removed). Likely an untested case or misinterpretation.  

4. **Step 4 (K2, CD)**:  
   - Before: Tracks = ["AD", "AE", "BC", "BE", "CD"] → C and D are **directly connected** (CD exists).  
   - Action: Press K2 → **Removes CD** (matches the rule).  

5. **Step 5 (K1, AB)**:  
   - Before: Tracks = ["AD", "AE", "BC", "BE"] → A and B are **indirectly connected** (via E).  
   - Action: Press K1 → **Adds AB** (matches the rule).  

6. **Step 6 (K1, AB)**:  
   - Before: Tracks = ["AB", "AD", "AE", "BC", "BE"] → A and B are **directly connected** (AB exists).  
   - Action: Press K1 → **Removes AB** (matches the rule).  

**Unresolved Cases:**  
- **Step 1 and Step 3** deviate from the rule. In Step 1, the inspection pair AB is disconnected, but AE (not AB) is added. In Step 3, the inspection pair BE is directly connected, but AD (not BE) is added. These may indicate alternative rules or misinterpretations of the trajectory. However, the evidence from other steps strongly supports the rule for direct/indirect/disconnected relationships.  

**Conclusion:**  
The rule holds for most cases (steps 2, 4, 5, 6). Steps 1 and 3 may involve exceptions or require further data. For now, the skill is to **add the inspection pair's track when disconnected/indirect, remove it when direct**.  

**Trajectory ID:** H20  
**Observations:**  
- Direct relationship → remove the inspection pair's track (steps 4, 6).  
- Indirect/disconnected → add the inspection pair's track (steps 2, 5).  
- Unresolved: Step 1 (added AE instead of AB), Step 3 (added AD instead of removing BE).
</trajectory_skill>