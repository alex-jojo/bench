<trajectory_skill id="H01">


### Skill: Button Actions Based on Inspection Pair Relationships

**Rules Observed:**
- **K1 (AB):**  
  - *If B and A are disconnected:* Add **AB** (e.g., Step 2 of H01).  
  - *If B and A are directly connected:* Remove **AB** (untested, but implied by Step 8 of H01, though AE was removed instead—conflict noted).  

- **K3 (BE):**  
  - *If B and E are disconnected:* Add **BE** (Step 3 of H01).  
  - *If B and E are indirectly connected:* Add **BE** (Step 3 of H01).  
  - *If B and E are directly connected:* Remove **BE** (untested, but implied by Step 4 of H01, though AC was added instead—conflict noted).  

- **K2 (CD):**  
  - *If C and D are disconnected:* Add **CD** (untested, but Step 5 of H01 removed **DE** instead—conflict noted).  

**Applicability:**  
- The button’s action targets the **inspection pair’s track** (e.g., K1 → AB, K3 → BE) **only when the relationship is disconnected or indirect**.  
- **Conflicts:** Some steps (e.g., Step 1 of H01, Step 4 of H01) show edits to unrelated tracks (e.g., AD, AC), suggesting additional, untested rules or exceptions.  

**Unresolved Cases:**  
- Actions on unrelated tracks (e.g., Step 1: K3 removes AD instead of BE) are unexplained.  
- No evidence yet for removing the inspection pair’s track when it is directly connected (e.g., K3 removing BE).  

**Supported Rules (Based on H01):**  
- Pressing a button **adds the inspection pair’s track** if the stations are **disconnected or indirectly connected**.  
- **Exceptions** exist (e.g., Step 1), but the above pattern holds for confirmed cases.  

**Citations:**  
- **H01-Step2:** K1 adds AB (disconnected A-B).  
- **H01-Step3:** K3 adds BE (indirect B-E).  
- **H01-Step4:** K3 adds AC (conflict: unrelated to BE).  

**Conclusion:**  
Use the inspection pair’s track for edits when the relationship is disconnected or indirect. Unexplained edits (e.g., Step 1) suggest further testing is needed.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill

**Button K1:**
- **If A and B are disconnected** (no direct track), **add AB**.  
  *Evidence*: Trajectory H02, Step 1: `before` had no AB, `after` added AB.  
- **If A and B are directly connected** (AB exists), **remove AE**.  
  *Evidence*: Trajectory H02, Step 4: `before` had AB and AE; `after` removed AE.  

**Button K3:**
- **If B and E are disconnected** (no direct track), **add BE**.  
  *Evidence*: Trajectory H02, Step 2: `before` had no BE, `after` added BE.  
- **If B and E are directly connected** (BE exists), **add AC**.  
  *Evidence*: Trajectory H02, Step 3: `before` had BE; `after` added AC.  

**Unresolved Cases:**  
- The rule for K3 when B and E are directly connected (adding AC) is based on a single observation. Further evidence is needed to confirm this is a consistent rule.  
- No evidence for K3 when B and E are indirectly connected (other than adding BE).  

**Applicability:**  
- These rules apply to the specific inspection pairs and relationships observed in this trajectory.  
- The same action (e.g., K1) can have different effects depending on the pre-press relationship of its inspection pair.  

**Trajectory ID:** H02  
**Observations:**  
- K1 toggles between adding AB (disconnected) and removing AE (direct).  
- K3 adds BE (disconnected) or AC (direct), but the latter requires further validation.
</trajectory_skill>

<trajectory_skill id="H03">


### Provisional Skill for Button Actions

**Observed Rules:**

1. **K2 (CD) when relationship is *direct* (CD present):**  
   - **Effect:** Removes the CD track.  
   - **Evidence:** Step 2 of trajectory H03 (before: CD present → after: CD removed).  

2. **K1 (AB) when relationship is *disconnected* (no path between A and B):**  
   - **Effect:** Adds the AB track.  
   - **Evidence:** Step 4 of trajectory H03 (before: no AB → after: AB added).  

3. **K3 (BE) when relationship is *indirect* (B and E connected via A):**  
   - **Effect:** Adds the BE track.  
   - **Evidence:** Step 5 of trajectory H03 (before: BE absent but A-B and A-E present → after: BE added).  

**Unresolved Cases:**

- **K2 (CD) when relationship is *indirect* or *disconnected*:**  
  - **Untested:** No consistent pattern observed (e.g., step 3 removes DE; step 6 adds BC).  
  - **Possibility:** Edits may target unrelated tracks or depend on other factors.  

- **K3 (BE) when relationship is *disconnected* (e.g., step 1):**  
  - **Untested:** Removes AD (unrelated to BE), but no other instances to confirm this behavior.  

- **K1 (AB) when relationship is *direct* (AB present):**  
  - **Untested:** Step 7 removes AC (unrelated to AB), but this may be a coincidental or context-dependent edit.  

**Conclusion:**  
The rules for **K2 (CD)** and **K1 (AB)** are supported by direct observations. Other cases require further evidence to confirm or refute.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance

**Button K1 (AB):**
- **If the inspection pair AB is disconnected** (no direct track, no path), **add AB** (observed in step H04-3).
- **If AB is direct** (track exists), **remove AE** (observed in step H04-6).

**Button K2 (CD):**
- **If CD is direct** (track exists), **remove CD** (observed in step H04-1).
- **If CD is disconnected** (no track, no path), **add BC** (observed in step H04-7).

**Button K3 (BE):**
- **If BE is disconnected** (no track, no path), **add BE** (observed in step H04-4).
- **If BE is direct** (track exists), **add AC** (observed in step H04-5).

---

### Evidence and Uncertainties

- **K1 (AB)**: Confirmed rules for both disconnected (add AB) and direct (remove AE) relationships. Supported by steps H04-3 and H04-6.
- **K2 (CD)**: Confirmed rules for direct (remove CD) and disconnected (add BC) relationships. Supported by steps H04-1 and H04-7.
- **K3 (BE)**: Rule for disconnected (add BE) is confirmed in step H04-4. Rule for direct (add AC) is confirmed in step H04-5. However, step H04-2 shows an unexplained removal of AD when BE is disconnected, which **conflicts** with the inferred rule. This may indicate an untested possibility or an error in the trajectory.

---

### Unresolved Cases

- **K3 (BE)**: The removal of AD in step H04-2 (when BE is disconnected) contradicts the inferred rule of adding BE. This case remains unexplained and untested by other steps.
- **K3 (BE)**: No evidence for what happens if BE is indirect (connected via other stations). This scenario is not observed in the trajectory.

---

### Summary

The skill applies the above rules based on observed relationships and edits. Conflicts (e.g., step H04-2) suggest the need for further testing to confirm or revise the rules.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance H05

**Supported Rules:**
- **K2 (CD):**  
  - If the relationship between **C** and **D** is **direct** (track CD exists), pressing K2 **removes CD**.  
  - If the relationship is **indirect** (C and D are connected via other stations, e.g., B), pressing K2 **removes a track connected to D** (e.g., DE in step 3).  
  - *Evidence:* Step 2 (direct → remove CD), Step 3 (indirect → remove DE).  

- **K3 (BE):**  
  - If the relationship between **B** and **E** is **indirect** (no direct track, but connected via A), pressing K3 **adds BE**.  
  - If the relationship is **direct** (track BE exists), pressing K3 **adds a track connected to B** (e.g., AC in step 6).  
  - *Evidence:* Step 5 (indirect → add BE), Step 6 (direct → add AC).  

- **K1 (AB):**  
  - If the relationship between **A** and **B** is **indirect** (no direct track, but connected via E-D-B or E-D-C-B), pressing K1 **adds AB** (step 4) or a track connected to B (e.g., BD in step 1).  
  - If the relationship is **direct** (track AB exists), pressing K1 **removes a track connected to A** (e.g., AC in step 7).  
  - *Evidence:* Step 1 (indirect → add BD), Step 4 (indirect → add AB), Step 7 (direct → remove AC).  

**Unresolved Cases:**  
- K1's behavior when the relationship is **indirect** is inconsistent (adds AB in step 4, BD in step 1). This suggests the rule may depend on additional context (e.g., existing tracks).  
- K3's action when the relationship is **direct** (step 6) adds an unrelated track (AC), which lacks a clear pattern.  

**Conclusion:**  
The button actions align with the inspection pair's relationship (direct/indirect) but may involve secondary tracks for edits. Further data is needed to resolve ambiguities in K1 and K3's behavior.  

**Trajectory Evidence Cited:**  
- H05 Steps 2, 3 (K2), 5, 6 (K3), 1, 4, 7 (K1).
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill: Button Effects Based on Inspection Pair Relationships

**Supported Rules from Trajectory H06:**

1. **K3 (BE):**
   - **If relationship is disconnected (B-E):**  
     Pressing K3 removes **AD** (observed in step 1 of H06).  
   - **If relationship is indirect (B-E):**  
     Pressing K3 adds **BE** (observed in step 4 of H06).  
   *Evidence: Trajectory H06 steps 1 and 4.*

2. **K2 (CD):**  
   - **If relationship is disconnected (C-D):**  
     Pressing K2 adds **BC** (observed in step 2 of H06).  
   *Evidence: Trajectory H06 step 2.*

3. **K1 (AB):**  
   - **If relationship is indirect (A-B):**  
     Pressing K1 adds **BD** (observed in step 3 of H06).  
   *Evidence: Trajectory H06 step 3.*

**Unresolved Cases:**  
- The exact target tracks for edits (e.g., AD, BC, BD) are specific to the observed trajectory and may not generalize without further testing.  
- No evidence exists for the effects of K1/K2/K3 when their inspection pairs are *directly connected* or when other relationships occur.  

**Applicability:**  
These rules apply to the observed states in H06. Further testing is required to confirm consistency across other states and relationships.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance H07

**Observed Rules:**

- **K1 (AB):**  
  - *When AB is disconnected (not present):* Adds **AB** (Step 1).  
  - *When AB is direct (present):* Removes **AE** (Step 5).  
  - *Unclear:* No evidence for indirect relationship (AB connected via other stations) or other edits.  

- **K3 (BE):**  
  - *When BE is disconnected (not present):* Adds **BE** (Step 2).  
  - *When BE is direct (present):* Removes **AE** and adds **AC** (Step 4).  
  - *Unclear:* No evidence for indirect relationship (BE connected via other stations).  

- **K2 (CD):**  
  - *When CD is disconnected (not present):* Adds **BC** (Step 3).  
  - *Unclear:* No evidence for direct/indirect relationships or other edits.  

**Supported Patterns:**  
- Pressing a button **adds the inspection pair’s track** if it is **disconnected** (e.g., K1 adds AB, K3 adds BE).  
- Pressing a button **modifies unrelated tracks** when the inspection pair is **direct** (e.g., K3 removes AE and adds AC, K1 removes AE when AB is present).  

**Unresolved Cases:**  
- **K2 (CD):** The edit (adding BC) does not target CD, the inspection pair. No rule explains this choice.  
- **K1/K3:** Edits on unrelated tracks (AE, AC) when the inspection pair is direct. No pattern links these to the inspection pair.  

**Evidence from Trajectory H07:**  
- Steps 1, 2, 3 align with adding the inspection pair’s track when disconnected.  
- Steps 4 and 5 show inconsistent edits (removing AE, adding AC) when the inspection pair is direct.  
- Goal not reached due to an extra track (AC) and missing BC (but BC was added in Step 3).  

**Conclusion:**  
The button press **adds the inspection pair’s track if disconnected**. When the pair is direct, edits target **unrelated tracks**, but the exact logic remains unclear. Future observations are needed to validate or refine this.  

```markdown
**Skill:**  
- Pressing K1 adds AB if AB is disconnected (no direct track); removes AE if AB is direct.  
- Pressing K3 adds BE if BE is disconnected; removes AE and adds AC if BE is direct.  
- Pressing K2 adds BC if CD is disconnected.  
- **Unresolved:** No rule explains edits on unrelated tracks when the inspection pair is direct.  
```
</trajectory_skill>

<trajectory_skill id="H08">


**Skill: Button Actions Based on Inspection Pair Relationships**

**Supported Rules:**
- **K1 (AB):**  
  - *If A and B are disconnected (no direct/indirect route), add AB.*  
  - *If A and B are directly connected, remove a track incident to A (e.g., AE).*  
  *(Observed in H08: Step 3 added AB when disconnected; Step 6 removed AE when AB was direct.)*

- **K2 (CD):**  
  - *If C and D are directly connected, remove CD.*  
  - *If C and D are disconnected, add a track incident to C (e.g., BC).*  
  *(Observed in H08: Step 1 removed CD when direct; Step 5 added BC when disconnected.)*

- **K3 (BE):**  
  - *If B and E are disconnected, remove a track incident to A (e.g., AD).*  
  - *If B and E are indirectly connected (via A), add BE.*  
  *(Observed in H08: Step 2 removed AD when disconnected; Step 4 added BE when indirect.)*

**Applicability:**  
These rules apply to the specific trajectory H08. The actions align with toggling the inspection pair’s track (add/remove) based on the pre-press relationship (direct/indirect/disconnected), though some edits target non-inspection-pair tracks (e.g., K2 adding BC instead of CD when disconnected).  

**Unresolved Cases:**  
- Whether K2’s "add BC" is specific to this state or a general rule for disconnected CD.  
- Whether K3’s removal of AD (non-inspection-pair track) when BE is disconnected is a one-off or part of a broader pattern.  

**Evidence Sources:**  
- **H08:** Steps 1–7 show consistent edits tied to inspection pair relationships, confirming the above rules for this instance.
</trajectory_skill>

<trajectory_skill id="H09">


### Provisional Skill: Button Actions Based on Inspection Pair Relationships

**Observations from Trajectory H09:**

1. **K1 (AB):**
   - **When relationship is disconnected (A-B not connected):** Pressing K1 adds **AB** (Step 4).
   - **When relationship is direct (A-B connected):** Pressing K1 removes **BC** (Step 7). This is an outlier and requires further validation.

2. **K2 (CD):**
   - **When relationship is direct (C-D connected):** Pressing K2 removes **CD** (Step 1).
   - **When relationship is disconnected (C-D not connected):** Pressing K2 adds **BC** (Step 3). This is inconsistent with the inspection pair (CD) but aligns with the goal state (BC is in the goal).

3. **K3 (BE):**
   - **When relationship is disconnected (B-E not connected):** Pressing K3 adds **BE** (Step 5).
   - **When relationship is direct (B-E connected):** Pressing K3 adds **AC** (Step 6). This is unexplained and may indicate a secondary rule or error.

**Supported Rules:**
- **K1 (AB):** Adds **AB** when A-B are disconnected. Confirmed by Step 4 (reward 0).
- **K3 (BE):** Adds **BE** when B-E are disconnected. Confirmed by Step 5 (reward 0).
- **K2 (CD):** Removes **CD** when C-D are directly connected. Confirmed by Step 1 (reward 0).

**Unresolved Cases:**
- **K2 (CD) when disconnected:** Adding **BC** (Step 3) is inconsistent with the inspection pair (CD). This may be a side effect or require additional data.
- **K1 (AB) when direct:** Removing **BC** (Step 7) lacks a clear rationale and needs further testing.
- **K3 (BE) when direct:** Adding **AC** (Step 6) is unrelated to the inspection pair (BE) and requires clarification.

**Conclusion:**  
The most reliable rules are **K1 (AB)** and **K3 (BE)** when their inspection pairs are disconnected. **K2 (CD)** removes its track when direct. Other actions (e.g., adding BC, removing BC, or adding AC) are untested or inconsistent and require further evidence.
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance

**Observations from Trajectory H10:**

- **K1 (AB):**  
  - When the relationship between A and B is **disconnected** (no direct track), pressing K1 **adds AB** (Step 3).  
  - When the relationship is **direct** (AB present), pressing K1 **removes AE** (Step 4).  
  - *Inconsistency:* The effect on AE (unrelated to AB) suggests the rule is not fully determined.  

- **K2 (CD):**  
  - When the relationship between C and D is **indirect** (connected via A), pressing K2 **removes DE** (Step 1).  
  - *Unresolved:* No clear rule for target track (DE is not part of the inspection pair).  

- **K3 (BE):**  
  - When the relationship between B and E is **disconnected** (no direct track), pressing K3 **removes AD** (Step 2).  
  - *Unresolved:* AD is not part of the inspection pair (BE), so the rule is ambiguous.  

**Supported Rules:**  
- **K1 (AB):**  
  - If the inspection pair (AB) is **disconnected**, pressing K1 **adds AB**.  
  - If the inspection pair (AB) is **direct**, pressing K1 **removes a track** (possibly unrelated, e.g., AE in Step 4).  

**Unresolved Cases:**  
- **K2 (CD)** and **K3 (BE):** No consistent rule for target track when the inspection pair’s relationship is indirect/disconnected. The edits (removing DE/AD) are unrelated to the inspection pair.  

**Trajectory Evidence:**  
- H10 Step 3: K1 adds AB when AB is disconnected.  
- H10 Step 4: K1 removes AE when AB is direct.  
- H10 Step 1: K2 removes DE when CD is indirect.  
- H10 Step 2: K3 removes AD when BE is disconnected.  

**Conclusion:**  
The skill for K1 is partially supported (adds AB when disconnected), but K2 and K3 require further data to resolve their target tracks. The observed edits for K2 and K3 may depend on other factors not captured in this trajectory.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
1. **K1 (AB):**
   - **Disconnected:** Add AB (e.g., step 2: H11).
   - **Direct:** Remove a track connected to A or B (e.g., step 7: H11 removed AE).

2. **K2 (CD):**
   - **Direct:** Remove CD (e.g., step 1: H11).
   - **Disconnected:** Add BC (e.g., step 4: H11).  
     *Unresolved case:* Step 5 (H11) had no change despite CD being disconnected; possible target track (CD?) not tested.

3. **K3 (BE):**
   - **Disconnected:** Add BE (e.g., step 3: H11).
   - **Direct:** Add AC (e.g., step 6: H11).

**Applicability:**
- Rules apply to the inspection pair’s relationship (direct/indirect/disconnected) before the press.
- Edits target tracks related to the inspection pair (e.g., BC for K2, AC for K3) or connected stations (e.g., AE for K1).

**Unresolved Cases:**
- Step 5 (H11): K2 pressed when CD was disconnected, but no change occurred. Could indicate a different target track (e.g., CD) or an untested rule variant. Not enough evidence to confirm. 

**Trajectory Evidence:**
- **H11** confirms rules for K1 (steps 2,7), K2 (steps 1,4), and K3 (steps 3,6).  
- Step 5 (H11) remains ambiguous for K2.  

**Conclusion:**  
Apply the above rules for K1, K2, and K3 based on the inspection pair’s pre-press relationship. Treat step 5 (H11) as an untested case for K2.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Instance

**Supported Rules:**
1. **K2 (CD):**  
   - *When the relationship between C and D is direct (track CD exists)*, pressing K2 **removes CD**.  
   - *Evidence:* Trajectory H12, Step 1: CD was removed after being present.  

2. **K3 (BE):**  
   - *When the relationship between B and E is disconnected (no track BE exists)*, pressing K3 **adds BE**.  
   - *Evidence:* Trajectory H12, Step 5: BE was added after being absent.  

3. **K1 (AB):**  
   - *When the relationship between A and B is indirect (connected via C)*, pressing K1 **adds a track connecting B to another station (e.g., BD)**.  
   - *Evidence:* Trajectory H12, Step 6: BD was added after A and B were indirectly connected via C.  

**Unresolved Cases:**  
- **K3 (BE):** In Step 2 of H12, pressing K3 when B and E were disconnected resulted in **removing AD** instead of adding BE. This contradicts the expected behavior, suggesting an untested possibility or a rule not yet confirmed.  
- **K2 (CD):** In Step 4 of H12, pressing K2 when C and D were disconnected resulted in **adding BC** instead of CD. This indicates an unresolved case where the target track differs from the inspection pair.  

**Applicability:**  
- The rules apply when the inspection pair's relationship matches the specified condition (direct, indirect, disconnected).  
- The target track may vary depending on the current map state, but the operation (add/remove) aligns with the relationship.  

**Limitations:**  
- The skill does not generalize to all possible states. For example, the effect of K2 when C and D are disconnected (Step 4) or K3 when B and E are disconnected (Step 2) remains ambiguous.  
- Additional evidence is needed to confirm whether the target track is always the inspection pair's track or if other patterns exist.  

**Trajectory Citations:**  
- H12, Step 1: K2 removed CD (direct).  
- H12, Step 5: K3 added BE (disconnected).  
- H12, Step 6: K1 added BD (indirect).  
- H12, Step 2: K3 removed AD (unresolved).  
- H12, Step 4: K2 added BC (unresolved).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules:**
- **K3 (BE):**  
  - If the relationship between **B** and **E** is **indirect**, pressing **K3** adds the **BE** track (direct connection).  
  - Example: Step 4 (before: B-E connected via C; after: BE added).  

- **K2 (CD):**  
  - If the relationship between **C** and **D** is **indirect** (connected via E), pressing **K2** removes a track (e.g., **DE**) that is part of the indirect path.  
  - Example: Step 1 (before: C-D connected via E; after: DE removed).  

- **K1 (AB):**  
  - If the relationship between **A** and **B** is **indirect**, pressing **K1** adds a track (e.g., **BD**) connected to one of the inspection pair’s stations (**B**).  
  - Example: Step 6 (before: A-B connected via C/E; after: BD added).  

**Unresolved Cases:**  
- **K2 (CD)** with **disconnected** relationship (C-D not connected) adds **BC** (connected to C). This may indicate a rule to add a track connected to the inspection pair’s station (C), but further evidence is needed to confirm.  
- **K3 (BE)** with **direct** relationship (BE already present) adds **AC**, which does not directly involve B or E. This action is unexplained by current observations.  

**Trajectory Evidence:**  
- **H13**:  
  - Step 4: K3 (BE, indirect) → **BE added** (confirmed).  
  - Step 6: K1 (AB, indirect) → **BD added** (confirmed).  
  - Step 1: K2 (CD, indirect) → **DE removed** (confirmed).  

**Conclusion:**  
Pressing a button modifies the map based on the **inspection pair’s pre-press relationship** (direct/indirect/disconnected). For **K3**, adding the inspection pair’s track (BE) when indirect is reliable. For **K2** and **K1**, actions involve adding/removing tracks connected to the inspection pair’s stations, but exceptions exist (e.g., K3 with direct relationship). Further data is needed to generalize these rules.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance H14

**Supported Rules:**

1. **K2 (CD):**
   - **Direct (CD present)** → **Remove CD** (Observed in step 1).
   - **Indirect (C-D connected via E)** → **Remove DE** (Observed in step 2).
   - **Disconnected (C-D not connected)** → **Add BC** (Observed in step 4).

2. **K3 (BE):**
   - **Indirect (B-E connected via C)** → **Add BE** (Observed in step 5).
   - **Direct (BE present)** → **Add AC** (Observed in step 6).
   - **Disconnected (B-E not connected)** → **Remove AD** (Observed in step 3).

**Applicability:**  
These rules are derived from the trajectory H14, where each button press corresponds to a specific edit based on the pre-press relationship of the inspection pair. For example, pressing **K2** when **CD** is indirect (connected via E) removes **DE**, and pressing **K3** when **BE** is disconnected removes **AD**.

**Unresolved Cases:**  
The rules are specific to the observed states in H14. Other scenarios (e.g., pressing K2 when CD is disconnected and targeting a different track than BC) are untested and remain possibilities. The same button may have different effects in different states, as per the problem statement.

**Evidence:**  
- Trajectory H14 confirms these edits for the listed relationships.  
- No conflicting observations are present in this trajectory.  

**Note:** These rules are provisional and apply only to the observed conditions in H14. Further testing is required to generalize beyond this instance.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance H15

**Supported Rules:**
- **K2 (CD):** When the inspection pair **CD** is **direct** (track CD exists), the button **removes CD**.  
  - *Evidence:* Step 3 (H15): `["CD"]` → `["AC","BD","BE","DE"]` after removing CD.  
- **K2 (CD):** When the inspection pair **CD** is **disconnected** (track CD does not exist), the button **removes DE**.  
  - *Evidence:* Step 5 (H15): `["DE"]` → `["AB","AC","BD","BE"]` after removing DE.  

**Unresolved Cases:**
- **K1 (AB):** When the inspection pair **AB** is **disconnected**, the button **sometimes adds AB** (step 4) and **sometimes adds BD** (step 2). This inconsistency suggests the rule depends on additional, unobserved factors.  
  - *Step 2:* `["AC","BE","CD","DE"]` (AB disconnected) → added BD.  
  - *Step 4:* `["AC","BD","BE","DE"]` (AB disconnected) → added AB.  
- **K3 (BE):** When the inspection pair **BE** is **direct** (track BE exists), the button **adds AC** (step 1). This is an isolated case and requires further validation.  

**Conclusion:**  
The only confirmed rule is for **K2 (CD)**: it removes the inspection pair's track when direct and removes DE when disconnected. For **K1 (AB)** and **K3 (BE)**, the effects are inconsistent or untested, requiring more data to generalize.  

---  
*Trajectory IDs cited: H15 (steps 3, 4, 5).*
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Button Press Effects

**Observed Rules from Trajectory H16:**

1. **K2 (CD) when relationship is *direct* (CD exists):**  
   - **Action:** Remove CD.  
   - **Evidence:** Step 1: Before state includes CD; after state removes it.  

2. **K2 (CD) when relationship is *disconnected* (CD not present, C and D not connected):**  
   - **Action:** Add BC (untested, but observed in Step 3).  
   - **Note:** This is an untested possibility; no other trajectories confirm this rule.  

3. **K3 (BE) when relationship is *disconnected* (BE not present, B and E not connected):**  
   - **Action:** Remove AD (untested, but observed in Step 2).  
   - **Note:** This is an untested possibility; no other trajectories confirm this rule.  

4. **K1 (AB) when relationship is *indirect* (A and B connected via C):**  
   - **Action:** Add BD (untested, but observed in Step 4).  
   - **Note:** This is an untested possibility; no other trajectories confirm this rule.  

**Unresolved Cases:**  
- The edits for K2, K3, and K1 in non-direct/disconnected/indirect relationships are not determined from this trajectory.  
- The target tracks (e.g., BC, AD, BD) are not directly tied to the inspection pairs (CD, BE, AB), suggesting potential alternative rules or contextual dependencies not captured here.  

**Conclusion:**  
Only the **K2 (CD) direct → remove CD** rule is confirmed. Other button-relationship pairs require further evidence to establish consistent rules.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Button Action Rules for Track Map Edits

**Supported Rules:**

1. **K1 (AB):**
   - **If AB is disconnected:** Add the direct track **AB**.
   - **If AB is direct:** Remove the direct track **AB**.
   - *Evidence:*  
     - Trajectory H17, Step 2: K1 pressed when AB was disconnected (initial tracks: AE, BC, DE) → added AB.  
     - Trajectory H17, Step 5: K1 pressed when AB was direct (before: AB, BC, BE) → removed AB.

2. **K2 (CD):**
   - **If CD is disconnected:** Remove a track connected to **D** (e.g., DE).  
   - *Evidence:*  
     - Trajectory H17, Step 4: K2 pressed when CD was disconnected (initial tracks: AB, AE, BC, BE, DE) → removed DE.

3. **K3 (BE):**
   - **If BE is indirect:** Add the direct track **BE**.  
   - *Evidence:*  
     - Trajectory H17, Step 3: K3 pressed when BE was indirectly connected (via A) → added BE.  
   - **If BE is disconnected:** Remove a track connected to **A** (e.g., AD).  
     - *Evidence:* Trajectory H17, Step 1: K3 pressed when BE was disconnected → removed AD.  
   - **If BE is direct:** Add a track connected to **A** (e.g., AC).  
     - *Evidence:* Trajectory H17, Step 5: K3 pressed when BE was direct → added AC.  

**Unresolved Cases:**  
- K3's behavior when BE is direct (Step 5) introduces ambiguity. The addition of AC (not BE) contradicts a strict toggle rule. This may indicate a secondary dependency (e.g., adding a track connected to A) but requires further data to confirm.  

**Application:**  
Use these rules to predict edits based on the inspection pair's pre-press relationship. For K3, prioritize the "indirect → add BE" and "disconnected → remove A-connected track" rules, and treat direct BE cases as untested unless more evidence emerges.
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Instance

**Skill:**  
When the inspection pair for a button has a specific relationship before the press, the button performs a predictable edit:  

1. **K1 (AB):**  
   - **If the relationship between A and B is indirect** (connected via other stations, e.g., A-D-C-B), **add track BD**.  
   - **If the relationship is disconnected** (no path exists between A and B), **add track AB**.  

2. **K2 (CD):**  
   - **If the relationship between C and D is direct** (track CD exists), **remove CD**.  
   - **If the relationship is indirect** (e.g., C-B-D), **remove track DE**.  

3. **K3 (BE):**  
   - **If the relationship between B and E is disconnected** (no path exists), **remove track BD**.  

**Evidence from Trajectory H18:**  
- **Step 1 (K1, indirect AB):** Added BD (trajectory ID H18, step 1).  
- **Step 5 (K1, disconnected AB):** Added AB (trajectory ID H18, step 5).  
- **Step 2 (K2, direct CD):** Removed CD (trajectory ID H18, step 2).  
- **Step 3 (K2, indirect CD):** Removed DE (trajectory ID H18, step 3).  
- **Step 4 (K3, disconnected BE):** Removed BD (trajectory ID H18, step 4).  

**Unresolved Cases:**  
- The rules for K2 and K3 edits (e.g., removing DE or BD) lack clear logical connection to the inspection pair. These may be context-specific or require further observations.  
- The same button (e.g., K1) performs different edits based on the relationship, as required by the problem's constraints.  

**Application:**  
For future tasks, classify the pre-press relationship of the inspection pair and apply the corresponding edit. This skill aligns with the observed trajectory and public feedback semantics.
</trajectory_skill>

<trajectory_skill id="H19">


**Skill:**  
- **K1** (AB): When AB is **indirect**, pressing K1 **adds BD** (H19 step 2).  
- **K2** (CD):  
  - If CD is **direct**, pressing K2 **removes CD** (H19 step 1).  
  - If CD is **disconnected**, pressing K2 **adds BC** (H19 step 3).  
  - If CD is **indirect**, pressing K2 **removes DE** (H19 step 5).  
- **K3** (BE): When BE is **direct**, pressing K3 **adds AC** (H19 step 4).  

**Unresolved Cases:**  
- No evidence for K1 when AB is **direct** or **disconnected**.  
- No evidence for K3 when BE is **indirect** or **disconnected**.  
- No other scenarios for K2's relationships beyond those observed in H19.  

**Observations:**  
- The edits align with the inspection pair's relationship (direct/indirect/disconnected) and specific target tracks in H19.  
- The same action (button press) and relationship consistently select the same edit in the tested cases.  
- Unconfirmed rules (e.g., K1 on direct AB, K3 on indirect BE) remain untested in this trajectory.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Instance H20

**Supported Rules:**
- **K2 (CD):**  
  - *If the relationship between C and D is **direct** (track CD exists), pressing K2 **removes CD**.*  
    - Observed in Step 1: Initial state has CD → removed after K2 press.  
  - *If the relationship between C and D is **indirect** (connected via other stations), pressing K2 **removes a track from the indirect path**.*  
    - Observed in Step 2: C and D are connected via A/E → removed DE (part of the indirect path C-E-D).  

- **K3 (BE):**  
  - *If the relationship between B and E is **indirect** (connected via C), pressing K3 **adds BE**.*  
    - Observed in Step 6: B and E are connected via C → BE added after K3 press.  

**Unresolved Cases:**  
- **K2 (CD):** When the relationship is **disconnected** (no path between C and D), pressing K2 **adds BC** (Step 4). This may indicate a rule to connect to one of the inspection pair's stations, but requires further evidence.  
- **K3 (BE):** When the relationship is **disconnected** (no path between B and E), pressing K3 **removes AD** (Step 3). This action is unrelated to BE and remains untested.  
- **K1 (AB):** When the relationship is **indirect** (connected via C), pressing K1 **adds BD** (Step 5). This may suggest adding a track adjacent to B, but lacks additional examples.  

**Conclusion:**  
The most consistent rules are for **K2 (direct → remove CD)** and **K3 (indirect → add BE)**. Other cases require further observation to confirm or refute.  

**Trajectory Evidence:**  
- H20 Steps 1, 2, 4, 6 support the above rules.  
- Step 3 (K3 removing AD) and Step 5 (K1 adding BD) remain unresolved.
</trajectory_skill>