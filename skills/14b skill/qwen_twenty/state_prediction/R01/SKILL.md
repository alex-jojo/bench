<trajectory_skill id="H01">


### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):** When the inspection pair **A-B** are **directly connected** (track AB exists), pressing K1 **removes** the AB track.  
  - *Evidence:* Step 3 of trajectory H01: AB is removed after being present (direct), leading to the goal state.

- **K3 (BE):** When the inspection pair **B-E** are **directly connected** (track BE exists), pressing K3 **removes** the BE track.  
  - *Evidence:* Step 1 of H01: BE is removed after being present (direct).

- **K2 (CD):** When the inspection pair **C-D** are **indirectly connected** (no direct CD track, but connected via B), pressing K2 **adds** a track (e.g., AD) that may indirectly support connectivity.  
  - *Evidence:* Step 2 of H01: CD is indirect, and AD is added. However, this action is **not consistent** with the inspection pair (CD), suggesting potential ambiguity or a rule not fully captured by this data.

**Unresolved Cases:**
- **K3 (BE) on Indirect Relationships:** When B-E are indirectly connected (e.g., via D-E), pressing K3 **removes** a track (e.g., DE) that is part of the existing path. This contrasts with K2's behavior in similar indirect scenarios (adding a new track), indicating **inconsistent rules** or missing context.  
  - *Evidence:* Step 4 of H01: BE is indirect, and DE is removed, breaking the B-E connection.

**Applicability:**
- Direct relationships (track present) for K1 and K3 are reliably removed.  
- Indirect relationships for K2 and K3 show **inconsistent edits** (add vs. remove), requiring further data to resolve.

**Untested Possibilities:**
- Whether K2 adds a track to **directly connect** C-D when indirect (e.g., adding CD).  
- Whether K3 removes a **different track** (e.g., BD) in indirect scenarios, depending on the current map state.  

**Conclusion:**  
Pressing a button removes its inspection pair’s track if they are directly connected. For indirect relationships, the action varies (add/remove), and the target track is not always the inspection pair’s. Further trajectories are needed to clarify these rules.  

**Trajectory Evidence:**  
- H01: K1 removes AB (direct), K3 removes BE (direct), K2 adds AD (indirect), K3 removes DE (indirect).
</trajectory_skill>

<trajectory_skill id="H02">


### Skill: Button Action Rules Based on Inspection Pair Relationship

**Observed Rules:**
1. **When the inspection pair is *indirectly* connected** (e.g., BE via B-C-D-E):  
   - Pressing the button **removes a track from the indirect path** (e.g., K3 removes DE in trajectory H02).

2. **When the inspection pair is *disconnected*** (e.g., AB with no direct or indirect path):  
   - Pressing the button **adds a track connected to one of the stations** (e.g., K1 adds AE in trajectory H02) and **removes a track connected to a station in the inspection pair** (e.g., K1 removes CD, connected to D).

3. **When the inspection pair is *directly* connected** (e.g., CD with direct track CD):  
   - Pressing the button **removes a track connected to one of the inspection pair’s stations** (e.g., K2 removes AC, connected to C).

**Applicability:**
- These rules are derived from trajectory H02, where each button press corresponds to the relationship of its inspection pair before the action.
- The **edit target** is not strictly the inspection pair’s stations but tracks **connected to them** (e.g., DE for BE, AC for CD, CD for AB).

**Unresolved Cases:**
- The specific track to remove/add is not consistently determined (e.g., why DE vs. CD in indirect cases). Alternative explanations exist (e.g., random track removal, priority to certain stations).  
- No evidence yet confirms whether the same rule applies universally across all states.  

**Citations:**
- Trajectory H02:  
  - K3 (BE, indirect) → removes DE.  
  - K2 (CD, direct) → removes AC.  
  - K1 (AB, disconnected) → adds AE, removes CD.  

**Conclusion:**  
Button actions depend on the inspection pair’s pre-press relationship. Indirect → remove from path; disconnected → add to a station and remove from another; direct → remove a connected track. Further data is needed to refine track selection logic.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Instance H03

**Supported Rules:**
- **K3 (BE):** When the relationship between **B** and **E** is **indirect**, the button adds the direct track **BE**.  
  - *Evidence:* Step 3 (trajectory H03) — BE was indirect before the press, and **BE** was added.

- **K1 (AB):**  
  - When the relationship between **A** and **B** is **disconnected**, the button adds **AE** (a track connecting A to another station).  
    - *Evidence:* Step 2 (trajectory H03) — AB was disconnected, and **AE** was added.  
  - When the relationship between **A** and **B** is **indirect**, the button removes **CD** (a track not directly related to AB).  
    - *Evidence:* Step 4 (trajectory H03) — AB was indirectly connected via E, and **CD** was removed.  

- **K2 (CD):** When the relationship between **C** and **D** is **direct** (CD is present), the button removes **AC** (a track connected to C).  
  - *Evidence:* Step 1 (trajectory H03) — CD was direct, and **AC** was removed.  

**Unresolved Cases:**
- The edit for **K1 (AB)** when the relationship is indirect (removing **CD**) lacks a clear pattern. This may be a one-off action or require additional data to confirm a general rule.  
- The edit for **K2 (CD)** when the relationship is direct (removing **AC**) is unexplained in terms of how the inspection pair (CD) maps to the target track (AC).  

**Applicability:**  
- Rules for **K3** and **K1** (disconnected case) are strongly supported by the trajectory.  
- Rules for **K2** and **K1** (indirect case) are tentative and require further validation.  

**Trajectory IDs:** H03 (steps 1–4).
</trajectory_skill>

<trajectory_skill id="H04">


### Skill: Button Press Effects Based on Inspection Pair Relationships

**Supported Rules:**

1. **K1 (AB):**  
   - **If relationship is "direct"** (AB is present):  
     - **Edit:** Remove AB.  
   - *Observed in trajectory H04, step 4 (before: AB, AD, BC, BD → after: AD, BC, BD).*

2. **K3 (BE):**  
   - **If relationship is "disconnected"** (no route between B and E):  
     - **Edit:** Add BE.  
   - *Observed in trajectory H04, step 5 (before: AD, BC, BD → after: AD, BC, BD, BE).*

3. **K2 (CD):**  
   - **If relationship is "disconnected"** (no route between C and D):  
     - **Edit:** Add BC.  
   - **If relationship is "indirect"** (C and D connected via other stations):  
     - **Edit:** Add AD.  
   - *Observed in trajectory H04, steps 1 (disconnected → add BC) and 3 (indirect → add AD).*

**Unresolved Cases:**  
- **K2 (CD):** No evidence for "direct" relationship (C and D already connected via CD).  
- **K1 (AB):** No evidence for "indirect" or "disconnected" relationships.  
- **K3 (BE):** No evidence for "direct" or "indirect" relationships.

**Trajectory Evidence:**  
- **H04:**  
  - Step 1: K2 (CD) on disconnected → add BC.  
  - Step 3: K2 (CD) on indirect → add AD.  
  - Step 4: K1 (AB) on direct → remove AB.  
  - Step 5: K3 (BE) on disconnected → add BE.  

**Conclusion:**  
These rules are supported by the observed trajectory. Other scenarios (e.g., K2 on direct CD, K1 on indirect AB) remain untested.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill

**Rules Derived from Trajectory H05:**

1. **K1 (AB):**
   - **Direct Relationship (AB exists):** Remove AB.
   - **Disconnected Relationship (no path between A and B):** Add a track connected to A (e.g., AE).
   - **Indirect Relationship (A-B connected via other stations):** Remove a track (e.g., CD), though the exact target is ambiguous.

2. **K2 (CD):**
   - **Direct Relationship (CD exists):** Remove a track connected to C (e.g., AC).
   - **Disconnected Relationship (no path between C and D):** Add a track connected to C (e.g., BC).

3. **K3 (BE):**
   - **Disconnected Relationship (no path between B and E):** Add BE.
   - **Indirect Relationship (B-E connected via other stations):** Remove a track connected to E (e.g., DE) or BE if it exists.

**Applicability & Unresolved Cases:**
- The rules for **direct** and **disconnected** relationships are strongly supported by the trajectory (e.g., K1 removes AB when direct, adds AE when disconnected).
- For **indirect** relationships, the action (e.g., removing CD in K1, DE in K3) is less consistent, suggesting variability in the target track based on the current map state. This requires further data to resolve.

**Citations:**
- Trajectory H05: Steps 1–8 demonstrate the above rules, with K1’s indirect action (removing CD) and K3’s indirect action (removing DE/BE) being key unresolved cases.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance H06

**Supported Rules:**
- **K1 (AB):**  
  - *If the relationship between A and B is direct (track AB exists), pressing K1 removes AB.*  
  - Evidence: Step 2 of H06 (before: AB present → after: AB removed).  

- **K3 (BE):**  
  - *If the relationship between B and E is direct (track BE exists), pressing K3 removes BE.*  
  - Evidence: Step 1 of H06 (before: BE present → after: BE removed).  

**Unresolved Cases:**
- **K2 (CD):**  
  - *When the relationship between C and D is disconnected (no direct or indirect path), pressing K2 adds a track (e.g., BC in Step 3 of H06).*  
  - *When the relationship is indirect (C-D connected via B), pressing K2 adds a track unrelated to the inspection pair (e.g., AD in Step 5 of H06).*  
  - **No consistent rule for K2** based on current evidence; the target track varies (BC, AD) depending on the state.  

**Conclusion:**  
Pressing K1 or K3 removes the direct track between their inspection pairs if it exists. For K2, the action depends on the state but often adds a track that may indirectly connect the inspection pair or serve another purpose. Further data is needed to generalize K2’s behavior.  

**Trajectory Evidence:**  
- H06 Steps 1–2 confirm direct-removal rules for K1 and K3.  
- H06 Steps 3–5 show K2’s variable behavior (adding BC, AD).
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance H07

**Observed Rules:**
- **K1 (AB):**  
  - If **A and B are disconnected** (no path exists), **add AE**.  
  - If **A and B are indirectly connected** (via other stations), **remove AE**.  
  - *Evidence:* Trajectory H07, steps 1 (disconnected → add AE) and 3 (indirect → remove AE).

- **K3 (BE):**  
  - If **B and E are directly connected** (track BE exists), **remove BE**.  
  - If **B and E are indirectly connected** (via other stations), **remove DE**.  
  - *Evidence:* Trajectory H07, steps 2 (direct → remove BE) and 4 (indirect → remove DE).

- **K2 (CD):**  
  - If **C and D are indirectly connected** (via other stations), **add AD**.  
  - *Evidence:* Trajectory H07, step 5 (indirect → add AD).

**Unresolved Cases:**  
- The rule for **K3** when **B and E are disconnected** (no path exists) is untested in this trajectory.  
- The logic for **K2** (adding AD) is not fully explained by the inspection pair CD; further data may clarify the target track selection.  

**Applicability:**  
This skill applies to the observed trajectory H07. Rules are derived from the relationship of the inspection pair before the press and the resulting track edit. Unconfirmed scenarios (e.g., K3 with BE disconnected) require further testing.
</trajectory_skill>

<trajectory_skill id="H08">


```markdown
**Skill for Trajectory H08:**

- **K1 (AB):**  
  - **Direct (AB present):** Remove AB (observed in step 1).  
  - **Indirect (A-B connected via D):** Remove a track connected to the indirect path (e.g., CD in step 4).  

- **K2 (CD):**  
  - **Direct (CD present):** Remove a track connected to C (e.g., AC in step 3).  

- **K3 (BE):**  
  - **Disconnected (no path between B and E):** Add BE (observed in step 5).  
  - **Indirect (B-E connected via D):** Remove a track connected to E (e.g., DE in step 2).  

**Unresolved:** The exact target track for K1 in indirect cases (e.g., CD in step 4) is not fully patterned, but the evidence rules out adding AB or removing tracks unrelated to the inspection pair.  
```
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill for Trajectory H09

**Observed Rules:**

1. **K1 (AB):**
   - **Direct Relationship (AB exists):** Pressing K1 removes **AB**.
   - **Indirect Relationship (AB connected via other stations):** Pressing K1 removes **CD** (observed in step 4).
   - *Unconfirmed:* Whether this pattern generalizes or if other edits (e.g., adding tracks) occur under different conditions.

2. **K2 (CD):**
   - **Direct Relationship (CD exists):** Pressing K2 removes **CD** (step 1).
   - **Disconnected Relationship (no path between C and D):** Pressing K2 adds **BC** (step 5).
   - *Unconfirmed:* Whether "BC" is a specific target or if other tracks could be edited under disconnected states.

3. **K3 (BE):**
   - **Direct Relationship (BE exists):** Pressing K3 removes **BE** (step 6).
   - **Disconnected Relationship (no path between B and E):** Pressing K3 adds **BE** (step 3).
   - *Consistent:* This aligns with the "toggle" pattern (add/remove based on presence).

**Unresolved Cases:**
- **K1's indirect edit (removing CD):** Only one example (step 4) exists. No evidence confirms if this is a rule or a coincidental effect.
- **K2's disconnected edit (adding BC):** Only one example (step 5). No evidence confirms if this is a rule or if other tracks (e.g., CE) might be edited instead.

**Evidence from Trajectory H09:**
- **Step 3 (K3, disconnected BE):** Added BE.
- **Step 5 (K2, disconnected CD):** Added BC.
- **Step 6 (K3, direct BE):** Removed BE.

**Conclusion:**  
Pressing a button toggles the inspection pair's track (add/remove) if the relationship is **direct** or **disconnected**. For **indirect** relationships, K1 and K2 edits target non-inspection tracks (CD and BC, respectively). These rules are provisional and require further validation.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Button Actions

**Rule Table for Button Actions:**
- **K1 (AB):**
  - **Direct (AB exists):** Remove AB.
  - **Indirect (A-B connected via other tracks):** Remove a track from the indirect path (e.g., CD in Step 3).
  - **Disconnected (A-B not connected):** Add AB (though Step 5 shows AE added, which may indicate an exception or data inconsistency).

- **K3 (BE):**
  - **Direct (BE exists):** Remove BE.
  - **Indirect (B-E connected via other tracks):** Remove a track from the indirect path (e.g., DE in Step 2).
  - **Disconnected (B-E not connected):** Add BE (confirmed in Step 4).

- **K2 (CD):**
  - **Direct (CD exists):** Remove CD.
  - **Indirect (C-D connected via other tracks):** Remove a track from the indirect path.
  - **Disconnected (C-D not connected):** Add CD (not observed in the given trajectory, but implied by the rule).

**Observations from Trajectory H10:**
- **Step 1 (K1):** AB is direct → Removed AB.
- **Step 2 (K3):** B-E are indirect (via D) → Removed DE (part of the path).
- **Step 3 (K1):** A-B are indirect (via C-D) → Removed CD (part of the path).
- **Step 4 (K3):** B-E are disconnected → Added BE.
- **Step 5 (K1):** A-B are disconnected → Should add AB, but AE was added (unexplained deviation).
- **Step 6 (K2):** C-D are disconnected → Added AD (not CD, suggesting a rule deviation or alternative logic).

**Unresolved Cases:**
- **Step 5 (K1):** Expected AB addition, but AE was added. This could indicate an untested possibility (e.g., adding a different track) or a data inconsistency.
- **Step 6 (K2):** Expected CD addition, but AD was added. This suggests the rule may not strictly apply to K2 or requires further data to confirm.

**Conclusion:**
The button actions primarily target the inspection pair’s relationship (direct/indirect/disconnected), modifying tracks accordingly. However, exceptions like Step 5 and Step 6 highlight the need for further testing to confirm the rules universally. For now, the skill applies the observed patterns, noting potential deviations. 

**Trajectory Cited:** H10 (Steps 1–6).
</trajectory_skill>

<trajectory_skill id="H11">


```markdown
### Skill: Button Effects Based on Inspection Pair Relationships

**K3 (BE):**
- **If the relationship between B and E is direct (BE exists):** Remove BE.
- **If the relationship is disconnected (no path):** Add BE.
- **If the relationship is indirect (path exists via other stations):** Remove a track from the existing path between B and E (e.g., DE in trajectory H11 step 1).

**K2 (CD):**
- **If the relationship between C and D is direct (CD exists):** Remove a track connected to C or D (e.g., AC in H11 step 2).
- **If the relationship is disconnected (no path):** Add a track connected to C or D (e.g., BC in H11 step 7).
- **If the relationship is indirect (path exists via other stations):** Add a track connected to C or D (e.g., AD in H11 step 8).

**K1 (AB):**
- **If the relationship between A and B is disconnected:** Add a track connected to A or B (e.g., AE in H11 step 3).
- **If the relationship is indirect (path exists via other stations):** Remove a track not directly related to AB (e.g., CD in H11 step 5). *Note: This is untested and may not generalize.*

**Evidence:**
- K3's behavior is supported by steps H11.1, H11.4, and H11.6.
- K2's behavior is supported by steps H11.2, H11.7, and H11.8.
- K1's behavior is partially supported (H11.3) but lacks consistent patterns in other steps.
```
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Button Actions

**Supported Rules:**

1. **K1 (AB):**  
   - **When** the relationship between A and B is **direct** (track AB exists), **remove AB**.  
   - *Evidence:* Trajectory H12, step 3: AB was present before K1 press, and removed afterward.  

2. **K3 (BE):**  
   - **When** B and E are **disconnected** (no track BE and no alternative route), **add BE**.  
   - **When** B and E are **directly connected** (track BE exists), **remove BE**.  
   - *Evidence:* Trajectory H12, steps 1 (added BE) and 4 (removed BE).  

3. **K2 (CD):**  
   - **When** C and D are **disconnected**, **add BC**.  
   - *Evidence:* Trajectory H12, step 2: CD was disconnected, and BC was added.  

**Unresolved Cases:**  
- **K2 (CD):** No evidence for actions when C and D are **directly connected** or **indirectly connected**.  
- **K1 (AB):** No evidence for actions when A and B are **disconnected** or **indirectly connected**.  

**Applicability:**  
- Rules apply to the observed relationships in the trajectory.  
- Other scenarios (e.g., K2 with CD connected) remain untested and require further data.  

**Trajectory ID:** H12.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance H13

**Rules Identified from Trajectory H13:**

1. **K1 (AB):**
   - **If AB is *direct* (present):** Remove AB.
   - **If AB is *disconnected* (no route between A and B):** Add AE.  
     *(Observed in step 4: A and B were disconnected, and AE was added.)*

2. **K3 (BE):**
   - **If BE is *direct* (present):** Remove BE.
   - **If BE is *indirect* (connected via other stations):** Remove DE.  
     *(Observed in step 3: B and E were connected via D-E, and DE was removed.)*

3. **K2 (CD):**
   - **If CD is *disconnected* (no route between C and D):** Add BC.  
     *(Observed in step 5: C and D were disconnected, and BC was added.)*
   - **If CD is *indirect* (connected via B):** Add AD.  
     *(Observed in step 6: C and D were connected via B, and AD was added.)*

**Applicability and Uncertainty:**
- These rules are supported by the trajectory's steps but are not proven to be universal. For example, K1's action when AB is disconnected (adding AE) is untested in other states.
- The edits for K2 (adding BC or AD) depend on the indirect connection path (via B) but may vary in other configurations.
- No evidence rules out alternative edits for untested relationships (e.g., K1 on indirect AB, K3 on disconnected BE).

**Trajectory Evidence:**
- **H13 steps 1–6** confirm the above rules for the observed relationships.  
- **Unresolved cases:** Whether K1 adds AE when AB is disconnected (only tested once), and whether K3 targets other tracks when BE is disconnected (not tested here).
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Button Actions

**Skill Summary:**  
- **K1 (AB):**  
  - *If the relationship between A and B is direct* (AB track exists), **remove AB**.  
  - *If the relationship is disconnected* (no AB track), **remove a track connected to A or B** (e.g., CD in step 5 of trajectory H14).  
- **K2 (CD):**  
  - *If the relationship between C and D is direct* (CD track exists), **remove a track connected to C or D** (e.g., AC in step 1 of H14).  
  - *If the relationship is disconnected* (no CD track), **add a track connected to C or D** (e.g., BC in step 6 of H14).  
- **K3 (BE):**  
  - *If the relationship between B and E is disconnected* (no BE track), **add BE** (e.g., step 4 of H14).  
  - *If the relationship is indirect* (e.g., B and E are connected via other stations), **remove a track connected to E** (e.g., DE in step 2 of H14).  

**Evidence from Trajectory H14:**  
- **K1 (AB):**  
  - Step 3: Direct (AB exists) → Remove AB.  
  - Step 5: Disconnected (no AB) → Remove CD (connected to D).  
- **K2 (CD):**  
  - Step 1: Direct (CD exists) → Remove AC (connected to C).  
  - Step 6: Disconnected (no CD) → Add BC (connected to C).  
- **K3 (BE):**  
  - Step 2: Disconnected (no BE) → Remove DE (connected to E).  
  - Step 4: Disconnected (no BE) → Add BE (inspection pair).  

**Unresolved Cases:**  
- K3's action when the relationship is indirect (not tested in H14).  
- K2's behavior when the relationship is indirect (not observed in H14).  

**Rule Applicability:**  
- Rules are context-dependent on the inspection pair's pre-press relationship.  
- Edits target tracks connected to the inspection pair's stations (e.g., C/D for K2, B/E for K3) or the inspection pair's track itself (e.g., AB for K1).  

**Caveats:**  
- Step 5 (K1) and Step 2 (K3) show inconsistent edits (removing unrelated tracks), suggesting possible exceptions or additional state-dependent logic.  
- Trajectory H14 does not test all combinations of relationships and actions.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Button Actions

**Supported Rules:**
- **Direct Relationship:** If the inspection pair's stations are directly connected (a track exists between them), pressing the button **removes that track**.
  - *Evidence:* 
    - **K3 (BE)** in step 1: BE was present (direct) → removed.
    - **K1 (AB)** in step 2: AB was present (direct) → removed.
    - **K2 (CD)** in step 3: CD was present (direct) → removed.
- **Disconnected Relationship:** If the inspection pair's stations are disconnected (no route exists), pressing the button **adds the track** between them.
  - *Evidence:* 
    - **K3 (BE)** in step 4: BE was disconnected → added.

**Unresolved Cases:**
- **Indirect Relationship:** No consistent rule is established for when the inspection pair is indirectly connected. 
  - *Observation:* In step 5 (K1, AB indirect), pressing the button removed **CD** (not AB or part of the AB path). This contradicts the direct/disconnected pattern and suggests an untested or context-dependent rule.

**Conclusion:**
- The button toggles the inspection pair's track **only when the relationship is direct or disconnected**. Indirect cases require further evidence to determine behavior. 

**Trajectory IDs:** H15 (steps 1–4 confirm direct/disconnected rules; steps 5–7 indicate unresolved indirect cases).
</trajectory_skill>

<trajectory_skill id="H16">


### Skill: K3's Rule for BE Relationship

**Supported Rules:**
- **K3 (BE):**  
  - If the relationship between B and E is **direct** (BE exists), the button press **removes BE** (e.g., step 1: `BE` removed from `["AB","BD","BE","DE"]` → `["AB","BD","DE"]`).  
  - If the relationship is **indirect** (B and E connected via other stations, e.g., B-D-E), the button press **removes a track from the indirect path** (e.g., step 2: `DE` removed from `["AB","BD","DE"]` → `["AB","BD"]`).  
  - If the relationship is **disconnected** (no path between B and E), the button press **adds BE** (e.g., step 4: `BE` added to `["BD"]` → `["BD","BE"]`).  

**Unresolved Cases:**  
- **K1 (AB):**  
  - Direct: Removes AB (step 3: `AB` removed from `["AB","BD","BE","DE"]` → `["BD","BE","DE"]`).  
  - Disconnected: Observed to add **AE** instead of AB (step 5: `AE` added to `["BD","BE"]` → `["AE","BD","BE"]`). This contradicts the expected rule of adding AB.  
- **K2 (CD):**  
  - Disconnected: Observed to add **BC** instead of CD (step 6: `BC` added to `["AE","BD","BE"]` → `["AE","BC","BD","BE"]`). No consistent pattern identified.  

**Conclusion:**  
K3’s behavior is fully determined by the relationship of its inspection pair (BE). K1 and K2’s rules are **untested or inconsistent** in this trajectory. Further data is needed to confirm their behavior.  

**Cited Trajectory:**  
- H16: Steps 1, 2, 4 (K3), 3 (K1), 5 (K1), 6 (K2).
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Button Press Effects

**Supported Rules:**

- **K1 (AB):**  
  - *Direct (AB exists):* Remove **AB**.  
  - *Indirect (A-B connected via E):* Remove **AE** (part of the indirect path).  
  - *Disconnected (no path):* Add **AE** (though this doesn’t directly connect A-B).  

- **K2 (CD):**  
  - *Direct (CD exists):* Remove **CD**.  
  - *Indirect (C-D connected via B):* Add **AD** (a track not part of the inspection pair, but aids connectivity).  

- **K3 (BE):**  
  - *Direct (BE exists):* Remove **BE**.  
  - *Indirect (B-E connected via D):* Remove **DE** (part of the indirect path).  
  - *Disconnected (no path):* Add **BE**.  

**Applicability:**  
These rules apply to the observed trajectory **H17**. For example:  
- In **step 1**, K3 (BE) with an indirect relationship (B-D-E) removes **DE**.  
- In **step 5**, K3 (BE) with a disconnected relationship adds **BE**.  
- In **step 3**, K2 (CD) with a direct relationship removes **CD**.  

**Unresolved Cases:**  
- The addition of **AE** in **step 4** (K1, disconnected A-B) does not directly connect A and B, suggesting the rule may not always prioritize direct connectivity.  
- The addition of **AD** in **step 8** (K2, indirect C-D) is untested for other scenarios (e.g., whether it affects other relationships).  

**Caveats:**  
- Rules are specific to the observed trajectory and may not generalize without further evidence.  
- The same action can have different effects in different states (e.g., K1 removes **AB** when direct but adds **AE** when disconnected).  

**Evidence Sources:**  
- Trajectory **H17** (steps 1–8) confirms these edits under specific pre-press relationships.  
- Failed episodes (e.g., step 4’s AE addition) show that edits may not always align with immediate connectivity goals.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Button Actions in Instance H18

**Observed Rules:**

1. **K1 (AB):**
   - **Direct (AB present):** Remove AB.  
     *Evidence:* Step 2 (H18): AB removed when AB was direct.  
   - **Disconnected (no path between A and B):** Add AE.  
     *Evidence:* Step 3 (H18): AE added when A and B were disconnected.  
   - **Indirect (path exists but no direct AB):** Remove AE.  
     *Evidence:* Step 4 (H18): AE removed when A and B were indirectly connected via E.  

2. **K2 (CD):**
   - **Direct (CD present):** Remove AC.  
     *Evidence:* Step 1 (H18): AC removed when CD was direct.  
   - **Disconnected (no path between C and D):** Add BC.  
     *Evidence:* Step 5 (H18): BC added when C and D were disconnected.  
   - **Indirect (path exists but no direct CD):** Add AD.  
     *Evidence:* Step 6 (H18): AD added when C and D were indirectly connected via B.  

3. **K3 (BE):**
   - **Direct (BE present):** Remove BE.  
     *Evidence:* Step 7 (H18): BE removed when BE was direct.  
   - **Indirect (path exists but no direct BE):** Remove DE.  
     *Evidence:* Step 8 (H18): DE removed when B and E were indirectly connected via D.  

**Unresolved Cases:**
- The target track for edits (e.g., AE for K1, AD for K2) is not explicitly tied to the inspection pair (AB, CD, BE) but depends on the current map state.  
- No evidence exists for K3 when the relationship is disconnected (no path between B and E).  
- The rules are based on a single trajectory (H18) and may not generalize.  

**Application:**  
Use these rules to predict edits based on the pre-press relationship of the inspection pair. Always verify with additional trajectories to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill: Pressing K2 (CD) toggles tracks connected to C or D based on the relationship between C and D. If C and D are directly connected (direct), remove a track connected to C or D (e.g., AC in H19 step 1). If indirectly connected (indirect), add a track connected to C or D (e.g., BC in H19 step 5).**

**Evidence from H19:**  
- **Step 1**: K2 pressed when CD was direct (CD present). Result: AC (connected to C) removed.  
- **Step 5**: K2 pressed when CD was indirect (C-D via B). Result: BC (connected to C) added.  
- **Step 6**: K2 pressed when CD was indirect (C-D via E and B). Result: AD (connected to D) added.  

**Unresolved Cases:**  
- The exact track edited (e.g., AC vs. BC vs. AD) depends on the current map state, not a fixed rule.  
- No evidence yet for K1 or K3's behavior beyond H19.  

**Applicability:**  
This rule applies to K2 in scenarios where the CD relationship is direct or indirect. Other buttons require further data.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Button Actions in Trajectory H20

**Rules Identified:**

1. **K3 (BE):**  
   - **If BE is direct (track exists):** Remove BE.  
   - **If BE is disconnected (no track):** Add BE.  
   *Evidence:*  
   - Step 2: BE was direct → removed.  
   - Step 4: BE was disconnected → added.  

2. **K2 (CD):**  
   - **If CD is direct (track exists):** Remove a track connected to **C** (e.g., AC).  
   - **If CD is disconnected (no track):** Add a track connected to **D** (e.g., AD).  
   *Evidence:*  
   - Step 1: CD was direct → AC (connected to C) removed.  
   - Step 6: CD was disconnected → AD (connected to D) added.  

3. **K1 (AB):**  
   - **If AB is disconnected (no track):** Unclear pattern.  
     - Step 3: Added AE (connected to A).  
     - Step 5: Removed CD (connected to D, not A/B).  
   *Unresolved:* Inconsistent effects; further data needed to confirm.  

**Unresolved Cases:**  
- K1’s behavior when AB is disconnected is ambiguous. The action may depend on other factors (e.g., presence of other tracks), but this trajectory does not clarify the rule.  

**Trajectory Cited:**  
- **H20** (Steps 2, 4 for K3; Steps 1, 6 for K2; Steps 3, 5 for K1).  

This skill applies to future tasks in this instance, assuming the same rules govern button actions.
</trajectory_skill>