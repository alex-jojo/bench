<trajectory_skill id="H01">


### Provisional Skill for Instance

**Rule:**  
- **K3 (BE):** When the relationship between B and E is *direct* (track exists), pressing K3 removes the BE track.  
- **K2 (CD):** When the relationship between C and D is *direct*, pressing K2 removes the CD track.  

**Observations from Trajectory H01:**  
- **Step 4:** Before state `["AD","BE","CD","CE","DE"]` (BE exists). Pressing K3 removes BE (direct → remove).  
- **Step 6:** Before state `["CD","CE","DE"]` (CD exists). Pressing K2 adds BC instead of removing CD (conflict with rule).  

**Unresolved Cases:**  
- **K2 (CD):** Inconsistent behavior. When CD is direct (step 6), it adds BC instead of removing CD. When CD is disconnected (step 2), it adds DE instead of adding CD.  
- **K1 (AB):** No consistent rule inferred. Pressing K1 when AB is disconnected (step 3) adds CD, not AB.  

**Conclusion:**  
The rule for **K3 (BE)** is confirmed (direct → remove). **K2 (CD)** and **K1 (AB)** require further data to resolve ambiguities.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Button Actions

**Observations from Trajectory H02:**

1. **K3 (BE) Button:**
   - **Direct Relationship (BE exists):** Removes BE (Step 1: `before` contains BE → `after` removes it).
   - **Disconnected Relationship (BE not connected):** Removes AD (Step 3: `before` contains AD, BD, CD; `after` removes AD). AD is connected to A, which is part of the inspection pair AB. This may indicate a rule to remove a track connected to one of the inspection pair's stations when the relationship is disconnected.

2. **K1 (AB) Button:**
   - **Indirect Relationship (AB not present but connected via D):** Adds CD (Step 2: `before` contains AD, BD; `after` adds CD).
   - **Disconnected Relationship (AB not connected):** Adds AB (Step 5: `before` contains BC, BD, CD; `after` adds AB).

3. **K2 (CD) Button:**
   - **Direct Relationship (CD exists):** Adds BC (Step 4: `before` contains CD; `after` adds BC).

**Supported Rules:**
- **K3** removes the inspection pair track (BE) when the relationship is **direct**. When disconnected, it removes a track connected to one of the inspection pair's stations (e.g., AD connected to A).
- **K1** adds the inspection pair track (AB) when the relationship is **disconnected**. When the relationship is **indirect**, it adds a track (CD) that may be part of the goal or connected to the inspection pair's stations.
- **K2** adds a track (BC) when the inspection pair (CD) has a **direct** relationship, possibly to complete the goal.

**Unresolved Cases:**
- The rule for **K1** when the relationship is **indirect** (adding CD) is untested in other scenarios. It may be specific to the trajectory or part of a broader pattern (e.g., adding a goal-relevant track).
- The removal of AD in Step 3 (K3, disconnected) is untested in other disconnected states. It may be a coincidence or part of a rule targeting connected tracks to the inspection pair.

**Skill Summary:**
- **K3** toggles the inspection pair track (BE) based on its relationship. If direct, remove BE; if disconnected, remove a track connected to one of the pair's stations (e.g., AD for A).
- **K1** adds the inspection pair track (AB) when disconnected. When indirect, it adds a track (e.g., CD) that may be part of the goal.
- **K2** adds a track (BC) when the inspection pair (CD) is direct, likely to complete the goal.

**Cited Trajectory:** H02 (Steps 1–5).
</trajectory_skill>

<trajectory_skill id="H03">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - *If A and B are disconnected* (no direct or indirect path), **add AB**.  
  - Observed in **H03 step 3** (before: no AB, after: added AB).

- **K3 (BE):**  
  - *If B and E are disconnected* (no path), **remove AD**.  
    - Observed in **H03 step 2** (before: AD present, after: removed AD).  
  - *If B and E are indirectly connected* (via A), **add BE**.  
    - Observed in **H03 step 4** (before: no BE, after: added BE).

- **K2 (CD):**  
  - *If C and D are indirectly connected* (via A), **remove AC**.  
    - Observed in **H03 step 1** (before: AC present, after: removed AC).  
  - *If C and D are disconnected* (no path), **add DE**.  
    - Observed in **H03 step 5** (before: no DE, after: added DE).

**Unresolved Cases:**  
- The rules for K2 and K3 involve edits to tracks not directly tied to their inspection pairs (e.g., K2 removes AC, K3 removes AD). This suggests the edit targets may depend on the current map state, not just the inspection pair.  
- No evidence confirms these rules apply universally (e.g., K2 might remove other tracks in different states).  

**Applicability:**  
- Rules apply only to the observed relationships and trajectories.  
- Trajectory **H03** establishes these patterns, but untested scenarios (e.g., K2 on a different disconnected state) remain uncertain.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
### Provisional Skill for Trajectory H04

**Observed Rules:**
- **K2 (CD) when C and D are indirectly connected** → *Remove AC*  
  (Step 1: C-D are indirectly connected via A; AC removed)
- **K1 (AB) when A and B are indirectly connected** → *Add CD*  
  (Step 2: A-B are indirectly connected via D; CD added)
- **K3 (BE) when B and E are disconnected** → *Remove AD*  
  (Step 4: B-E are disconnected; AD removed)  

**Unresolved Cases:**  
- **K3 (BE) with B-E disconnected** had inconsistent effects (Step 3: no change, Step 4: AD removed). The rule "remove AD" is inferred from the final action, but Step 3 contradicts this, suggesting an untested possibility or environmental variability.

**Evidence:**  
- **K2**: Confirmed by Step 1 (AC removed after K2 press).  
- **K1**: Confirmed by Step 2 (CD added after K1 press).  
- **K3**: Confirmed by Step 4 (AD removed after K3 press), though Step 3 shows no change under the same conditions.  

**Conclusion:**  
The button actions are tied to the inspection pair’s pre-press relationship. However, **K3’s rule** may require further testing to resolve the inconsistency.  
```
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: K3 adds BE when BE is indirectly connected

**Supported Rules:**
- **K3 (BE) adds BE** when the relationship between B and E is **indirect**.  
  - Observed in trajectory **H05**, step 4: Before pressing K3, B and E are connected via **B-C-E** (indirect), and the action adds **BE** (the inspection pair's track). This aligns with the rule: *if the inspection pair is indirectly connected, add their direct track*.

**Unresolved Cases:**
- **K1 (AB)** and **K2 (CD)**: No consistent rule is established from this trajectory.  
  - Example: In step 2 of H05, K1 (AB) adds **CD** (not AB) when AB is indirectly connected. In step 1, K2 (CD) adds **DE** (not CD) when CD is disconnected. These actions do not follow a clear pattern tied to the inspection pair or their relationship.  
  - **Untested possibilities**: K1/K2 might toggle tracks unrelated to their inspection pairs, or their rules depend on other unobserved factors (e.g., proximity to the goal).  

**Evidence:**
- **H05**: Confirms K3 adds BE when BE is indirectly connected.  
- **No evidence** for K1/K2 rules in this trajectory.  

**Conclusion:**  
Use **K3** to add **BE** when B and E are indirectly connected. For K1/K2, further observations are needed to determine their rules.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Instance

**Skill:**  
For each button press, if the inspection pair's stations are **directly connected** (track exists), the action **removes their track**. If they are **disconnected** (no track and no path), the action **adds their track**. **Indirect relationships** (connected via other stations) are not consistently resolved in the observed steps and remain untested.

---

**Evidence from Trajectory H06:**

- **K3 (BE):**  
  - Step 3: BE is **direct** (present) → **removed**.  
  - Step 6: BE is **disconnected** (absent, no path) → **added**.  

- **K1 (AB):**  
  - Step 5: AB is **disconnected** (absent, no path) → **added**.  
  - Step 7: AB is **direct** (present) → **removed** (though AE was removed instead, this contradicts the pattern, suggesting possible exceptions or incomplete data).  

- **K2 (CD):**  
  - Step 1: CD is **indirect** (path C-A-D) → **AC removed** (no clear rule).  
  - Step 8: CD is **direct** (present) → **BC added** (conflicts with the direct → remove rule).  

---

**Unresolved Cases:**  
- **Indirect relationships** (e.g., step 1, K2) do not follow a clear pattern. The edit (removing AC) does not target the inspection pair's track (CD) or directly resolve the indirect connection.  
- **Conflicting edits** (e.g., step 7, K1) suggest the rule may not always apply strictly or may depend on other unobserved factors.  

**Conclusion:**  
The rule **add/remove the inspection pair's track** based on **direct/disconnected** relationships is supported in most cases. **Indirect relationships** and **conflicting edits** remain untested or unresolved.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Button Press Effects

**Observed Rules:**

- **K1 (AB):**
  - **Disconnected (A-B):** Pressing K1 **adds AB** (e.g., step 4: initial tracks AE, DE; after adding AB).
  - **Direct (AB present):** Pressing K1 **removes a track connected to A** (e.g., step 6: removes AE when AB is present).

- **K3 (BE):**
  - **Direct (BE present):** Pressing K3 **removes BE** (e.g., step 7: removes BE to reach the goal).
  - **Disconnected (B-E):** Pressing K3 **removes a track connected to E** (e.g., step 3: removes AD, which connects A-D, a neighbor of E).

- **K2 (CD):**
  - **Indirect (C-D connected via A):** Pressing K2 **removes a track connected to C** (e.g., step 1: removes AC).
  - **Disconnected (C-D):** Pressing K2 **adds a track connected to D** (e.g., step 2: adds DE).

**Unresolved Cases:**
- K2's behavior when relationship is **direct (CD present)** is untested in this trajectory.
- K1's removal of non-AB tracks (e.g., AE) when AB is present lacks a clear general rule (e.g., step 6).

**Trajectory Evidence:**
- **H07** confirms K1 adds AB when disconnected (step 4) and removes AE when AB is direct (step 6).
- **H07** confirms K3 removes BE when direct (step 7) and removes AD when B-E are disconnected (step 3).
- **H07** confirms K2 removes AC when C-D are indirect (step 1) and adds DE when C-D are disconnected (step 2). 

**Conclusion:**  
This skill applies to the instance, but further testing is needed to confirm consistency, especially for untested cases like K2 with direct C-D relationships or K1's target track selection when AB is direct.
</trajectory_skill>

<trajectory_skill id="H08">


### Provisional Skill

**Skill:**  
When the inspection pair is **BE (K3)** and the relationship between B and E is **indirect**, the button press **adds** the **BE** track. When the relationship is **direct**, the button press **removes** the **BE** track. This is supported by:  
- **Step 3 (H08):** Before the press, B and E were indirectly connected (via D). Pressing K3 added BE.  
- **Step 6 (H08):** Before the press, B and E were directly connected (BE was present). Pressing K3 removed BE.  

**Unresolved Cases:**  
- Other buttons (K1, K2) show inconsistent edits (e.g., K2 removed AC when CD was indirectly connected, added DE when CD was disconnected, and added BC when CD was directly connected). No clear rule for K1 or K2 is established from this trajectory.  
- The rule for K3 is confirmed by two steps, but further evidence is needed to ensure it generalizes.  

**Alternative Explanations:**  
- The rule for K3 may depend on the presence of the BE track (toggle), but this is consistent with the observed steps.  
- Other buttons may involve context-dependent edits not captured here.  

**Trajectory Evidence:**  
- **H08 Steps 3 & 6** confirm the K3 rule for BE.  
- Other steps (1, 2, 4, 5) suggest K1/K2 edits are context-specific but lack a clear pattern.
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
### Skill for Instance H09

**Supported Rule:**  
When the inspection pair has a **direct** connection (track exists), the button **removes that track**. When the relationship is **disconnected** (no route exists), the button **adds that track**. 

**Applicability:**  
- **K3 (BE):**  
  - Step 1: Direct (BE present) → **Remove BE**.  
  - Step 6: Disconnected (BE absent) → **Add BE**.  
- **K2 (CD):**  
  - Step 5: Disconnected (CD absent) → **Add DE** (connected to D).  
  - Step 2: Indirect (C-D connected via A) → **Remove AC** (connected to C).  
- **K1 (AB):**  
  - Step 3: Direct (AB present) → **Remove AE** (connected to A).  

**Unresolved Cases:**  
- **K2 (CD):** Indirect relationships (e.g., Step 2) may trigger removal of tracks connected to C or D, but the choice of which track to remove/add is not consistently determined.  
- **K1 (AB):** Direct relationships may remove tracks connected to A (e.g., AE), but the selection of which track is unclear.  

**Evidence:**  
- Trajectory H09 confirms the toggle behavior for K3 (BE) and partial alignment for K1/K2.  
- Other steps (e.g., Step 2, Step 5) suggest the button may interact with **connected tracks** of the inspection pair’s stations, but this requires further testing.  

**Conclusion:**  
The button toggles the inspection pair’s track when the relationship is direct/disconnected. For indirect relationships, the button may modify other connected tracks, but this requires more data to confirm.
```
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill

**Rule for K3 (BE):**  
When the relationship between B and E is *indirect* (no direct track, but connected via other stations), pressing **K3** adds the direct track **BE**.  

**Observations from Trajectory H10:**  
- In step 5, the relationship between B and E was indirect (connected via C and D). Pressing **K3** added **BE**, confirming the rule.  
- No evidence contradicts this rule in the provided trajectory.  

**Unresolved Cases:**  
- Rules for **K1 (AB)** and **K2 (CD)** are ambiguous. For example:  
  - Pressing **K2** in step 1 removed **AC** (unrelated to CD), while in step 2 added **DE** (also unrelated to CD).  
  - Pressing **K1** in step 3 added **CD** (unrelated to AB).  
- These actions may depend on other factors (e.g., track connectivity, budget constraints) not captured by the inspection pair's relationship alone.  

**Conclusion:**  
The only confirmed rule is for **K3 (BE)**. Further data is needed to determine rules for **K1** and **K2**.  

```markdown
**Skill:**  
- If the inspection pair for K3 (BE) is *indirect*, pressing K3 adds BE.  
- Rules for K1 and K2 remain untested in this trajectory.  
```
</trajectory_skill>

<trajectory_skill id="H11">


### Skill: Button Press Effects Based on Inspection Pair Relationships

**Supported Rules from Trajectory H11:**

1. **K1 (AB):**
   - **If AB is *indirect* (connected via other stations):** Add **CD** (observed in Step 2).
   - **If AB is *disconnected* (no path):** Add **AB** (observed in Step 7).

2. **K2 (CD):**
   - **If CD is *disconnected* (no path):** Add **DE** (observed in Step 1).
   - **If CD is *direct* (track CD exists):** Add **BC** (observed in Step 5).

3. **K3 (BE):**
   - **If BE is *direct* (track BE exists):** Remove **BE** (observed in Step 3).
   - **If BE is *indirect* (connected via other stations):** Add **BE** (observed in Step 6).
   - **If BE is *disconnected* (no path):** Remove **AD** (observed in Step 4).

**Applicability and Unresolved Cases:**
- These rules are derived from the single trajectory **H11** and apply to the specific button-relationship pairs observed here. For example:
  - K2's rule for *direct* CD (add BC) is supported once; further evidence is needed to confirm consistency.
  - K3's *disconnected* BE rule (remove AD) is untested in other contexts and may not generalize.
- **Unresolved cases:** No observations exist for K1 when AB is *direct* (no track AB exists in the trajectory). Similarly, K2's *indirect* CD case is untested.

**Citations:**
- **Step 1 (H11):** K2 (CD) added DE when CD was disconnected.
- **Step 2 (H11):** K1 (AB) added CD when AB was indirectly connected.
- **Step 3 (H11):** K3 (BE) removed BE when BE was direct.
- **Step 4 (H11):** K3 (BE) removed AD when BE was disconnected.
- **Step 5 (H11):** K2 (CD) added BC when CD was direct.
- **Step 6 (H11):** K3 (BE) added BE when BE was indirectly connected.
- **Step 7 (H11):** K1 (AB) added AB when AB was disconnected.
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Trajectory H12

**Supported Rules:**
- **K3 (BE):** If the inspection pair (BE) has a *direct* relationship (track exists), **remove the track BE**.  
  - *Evidence:* Step 2 of H12: BE was direct (track present) → removed BE.  

- **K1 (AB):** If the inspection pair (AB) has a *disconnected* relationship (no route exists), **add track AB**.  
  - *Evidence:* Step 4 of H12: AB was disconnected → added AB.  

**Unresolved Cases:**
- **K1 (AB):** When the relationship is *indirect* (e.g., Step 1 of H12: AB connected via E), the action added **CD** (K2’s inspection pair). This is untested and inconsistent with the above rule.  
- **K2 (CD):** When the relationship is *direct* (CD present in Step 3 of H12), the action added **BC** (not CD or any inspection pair). This is unresolved.  
- **K1 (AB):** When the relationship is *direct* (Step 5 of H12: AB present), the action removed **AE** (not AB). This contradicts the rule for disconnected cases and is untested.  

**Conclusion:**  
The only confirmed rules are for **K3 (BE)** when direct and **K1 (AB)** when disconnected. Other cases (e.g., K1 with indirect or direct relationships, K2) remain untested or inconsistent with current observations. Future tasks should prioritize testing K1’s behavior on indirect relationships and K2’s actions on direct relationships.  

**Trajectory Cited:** H12 (Steps 1–5).
</trajectory_skill>

<trajectory_skill id="H13">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules:**
- **K1 (AB):**  
  - *If A and B are disconnected* (no direct or indirect path), **add AB**.  
  - *Example:* In trajectory H13, pressing K1 when A and B were disconnected added AB directly.

- **K2 (CD):**  
  - *If C and D are indirectly connected* (e.g., via A), **remove a track connected to C or D** (e.g., AC or AD).  
  - *If C and D are disconnected*, **add a track connected to C or D** (e.g., DE or CE).  
  - *Example:* In H13, pressing K2 when C-D were indirectly connected (via A) removed AC; later, when disconnected, it added DE (connected to D).

- **K3 (BE):**  
  - *If B and E are directly connected* (track BE exists), **remove BE**.  
  - *Example:* In H13, pressing K3 when BE was present removed it.

**Applicability:**  
These rules apply when the inspection pair’s relationship (direct/indirect/disconnected) matches the observed conditions. The action targets a track connected to one of the inspection pair’s stations (e.g., C or D for K2).

**Unresolved Cases:**  
- For K2, the choice of which track to add/remove (e.g., AC vs. AD, DE vs. CE) depends on the current map state, not a fixed rule.  
- No evidence yet for K2’s behavior when C-D are directly connected (e.g., if CD already exists).  

**Trajectory Evidence:**  
- H13: K2 removed AC (indirect C-D), added DE (disconnected C-D).  
- H13: K1 added AB (disconnected A-B).  
- H13: K3 removed BE (direct B-E).  

**Conclusion:**  
The button actions modify tracks connected to the inspection pair’s stations, with the operation (add/remove) determined by the pre-press relationship. This skill generalizes the observed behavior in H13.
</trajectory_skill>

<trajectory_skill id="H14">


### Skill: Toggle Inspection Pair Track Based on Relationship

**Observed Rules:**
- **K1 (AB):**  
  - If A and B are **disconnected**, add **AB** (e.g., step 2).  
  - If A and B are **directly connected**, remove **AB** (e.g., step 7).  

- **K3 (BE):**  
  - If B and E are **indirectly connected** (via A), add **BE** (e.g., step 3).  
  - If B and E are **disconnected**, remove a track **not involving B or E** (e.g., step 1: remove **AD**).  
  - If B and E are **directly connected**, remove a track **not involving B or E** (e.g., step 6: remove **CE**).  

- **K2 (CD):**  
  - If C and D are **disconnected**, toggle **DE** (add in step 4, remove in step 5).  

**Unresolved Cases:**  
- K3's edit when B and E are disconnected or directly connected does not target the inspection pair's track (BE) but unrelated tracks (AD, CE). This contradicts the hypothesis that edits target the inspection pair's track.  
- The rule for K2 (CD) toggling **DE** instead of **CD** lacks a clear rationale.  

**Evidence:**  
- **H14** steps 2, 3, 4, 5, 7 support the toggle rules for K1 and K2.  
- **H14** steps 1 and 6 show inconsistent behavior for K3, possibly due to untested edge cases or alternative rules.  

**Conclusion:**  
The skill is to **toggle the inspection pair's track** (AB for K1, BE for K3, CD for K2) based on the relationship between the pair. However, **K3's edits in H14 deviate from this pattern**, suggesting unresolved variability in the rule. Further data is needed to confirm consistency.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Button Actions

**Observed Rules from Trajectory H15:**

1. **K1 (AB):**
   - **Disconnected AB:** Add track **AB** (Step 2: Before: no AB; After: AB added).
   - **Direct AB:** Remove a track connected to **A** or **B** (Step 4: AE removed, connected to A).

2. **K3 (BE):**
   - **Indirect BE:** Add track **BE** (Step 3: Before: BE absent but A-E connected; After: BE added).
   - **Disconnected BE:** Remove a track connected to **E** (Step 1: AD removed, indirectly connected to E via D-DE).

**Supported Rules:**
- **K1** toggles between adding AB (if disconnected) or removing a connected track (if direct).
- **K3** adds BE (if indirect) or removes a track connected to E (if disconnected).

**Unresolved Cases:**
- The exact track removed when **K3** acts on disconnected BE is untested (only AD removed in Step 1).
- **K1** removing a track connected to A/B may vary depending on the map state (e.g., AE removed in Step 4, but other tracks like AC or AB could be targeted in other scenarios).

**Trajectory Evidence:**
- **H15 Steps 2 & 3** confirm **K1** adds AB (disconnected) and **K3** adds BE (indirect).
- **H15 Steps 1 & 4** show **K3** removes AD (E-connected) and **K1** removes AE (A-connected) when relationships are disconnected/direct, respectively.
</trajectory_skill>

<trajectory_skill id="H16">


**Skill for H16:**

- **K1** adds **AB** when AB is disconnected (step 2: `before` had no AB, `after` added it). When AB is direct (step 4: `before` had AB), it removes **AE** (unrelated to AB, but observed in step 4).  
- **K2** adds **BC** when CD is direct (step 3: CD was present, and BC was added).  
- **K3** removes **AD** when BE is disconnected (step 1: BE had no path, AD removed). When BE is indirect (step 5: BE connected via BC-CE), it adds **BE**.  

**Unresolved:**  
- K1’s removal of AE when AB is direct lacks a clear connection to the inspection pair AB.  
- K3’s target track (AD) during BE disconnection is unrelated to BE, suggesting potential variability in target selection.  

**Citations:**  
- Step 2: `before` `["AD","AE","CD","CE"]` → `after` `["AE","CD","CE"]` (K3 removed AD).  
- Step 5: `before` `["AB","BC","CD","CE"]` → `after` `["AB","BC","BE","CD","CE"]` (K3 added BE).
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Button Press Effects on Track Map

**Rules Derived from Trajectory H17:**

1. **K1 (AB):**
   - **Disconnection (no AB track, but A/B connected via others):**  
     Pressing K1 **adds AB** (e.g., Step 5: added AB when A/B were disconnected).  
   - **Direct Connection (AB present):**  
     Pressing K1 **removes a track connected to A or B** (e.g., Step 6: removed AE, connected to A).  
   - **Indirect Connection (A/B connected via others):**  
     Pressing K1 **adds a track connected to A or B** (e.g., Step 3: added CD, which connects to D (via AD) and C; though not directly to A/B, this may require further validation).

2. **K2 (CD):**
   - **Disconnection (C/D not connected):**  
     Pressing K2 **adds a track connected to D** (e.g., Step 2: added DE, connected to D).  
   - **Indirect Connection (C/D connected via others):**  
     Pressing K2 **removes a track connected to C** (e.g., Step 1: removed AC, connected to C).  
   - **Direct Connection (CD present):**  
     Pressing K2 **adds a track connected to C** (e.g., Step 7: added BC, connected to C).

3. **K3 (BE):**
   - **Indirect Connection (B/E connected via others):**  
     Pressing K3 **adds BE** (e.g., Step 8: added BE when B/E were indirectly connected via A-D-E).  
   - **Disconnection (B/E not connected):**  
     Pressing K3 **does nothing** (e.g., Step 4: no change when B/E were disconnected).

---

**Unresolved Cases:**  
- **K1's action when A/B are indirectly connected (Step 3):**  
  The addition of **CD** (not directly connected to A/B) is inconsistent with the rule of adding tracks connected to A/B. This may require further observation to confirm if it's an exception or part of a broader pattern.

**Evidence Summary:**  
- **Supported Rules:** K2 and K3 actions align with their inspection pairs and relationship states.  
- **Uncertain Rule:** K1's behavior in indirect connection cases needs more data.  

**Apply these rules to predict edits based on the inspection pair's relationship state.**
</trajectory_skill>

<trajectory_skill id="H18">


### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):**  
  - If **direct** (AB is present), **remove AB**.  
  - If **disconnected** (no path between A and B), **add AB**.  
  - *Untested:* Indirect (connected via other stations) → observed to add CD in one case, but no consistent rule inferred.

- **K2 (CD):**  
  - If **indirect** (C and D connected via other stations), **remove AC** (observed in step H18-1).  
  - If **direct** (CD is present), **add BC** (observed in step H18-7).  
  - *Untested:* Disconnected (no path between C and D).

- **K3 (BE):**  
  - If **direct** (BE is present), **remove BE** (observed in step H18-3).  
  - If **disconnected** (no path between B and E), **remove AE** (observed in step H18-4).  
  - *Untested:* Indirect (connected via other stations).

**Evidence:**  
- **K1** tested in steps H18-5 (disconnected → add AB), H18-6 (direct → remove AB).  
- **K2** tested in steps H18-1 (indirect → remove AC), H18-7 (direct → add BC).  
- **K3** tested in steps H18-3 (direct → remove BE), H18-4 (disconnected → remove AE).  

**Unresolved Cases:**  
- Indirect relationships for K2 and K3 have no observed rules.  
- The target tracks for edits (e.g., AC, BC, AE) are specific to the trajectory and may not generalize.  

**Application:**  
Use the tested rules for direct/disconnected states. For indirect states, avoid assumptions; further data is needed.
</trajectory_skill>

<trajectory_skill id="H19">


### Provisional Skill

**Observations from trajectory H19:**

- **K1 (AB):**
  - When **AB is disconnected** (e.g., step 5), pressing **K1 adds AB** (direct connection).
  - When **BC is present** (step 8), pressing **K1 removes BC** (indirect effect not tied to AB).

- **K2 (CD):**
  - When **CD is disconnected** (step 1), pressing **K2 adds DE** (connects D to E, indirectly linking C and D via E).
  - When **CD is indirectly connected** (step 2), pressing **K2 removes AC** (removes a track connected to C).
  - When **BC is disconnected** (step 7), pressing **K2 adds BC** (connects B to C, indirectly linking C to D via B).

- **K3 (BE):**
  - When **BE is disconnected** (step 6), pressing **K3 adds BE** (direct connection).
  - When **BE is disconnected** (step 4), pressing **K3 removes AE** (removes a track connected to E).

**Supported Rules:**
1. **If the inspection pair is disconnected**, the button **adds their direct track** (e.g., K1 adds AB, K3 adds BE).
2. **If the inspection pair is indirectly connected**, the button **removes a track connected to one of the pair** (e.g., K2 removes AC, K3 removes AE).
3. **If the inspection pair is directly connected**, the button **removes a track connected to one of the pair** (e.g., K1 removes BC).

**Unresolved Cases:**
- **K2 (CD)** in step 1 adds **DE** instead of **CD**, suggesting the rule may prioritize indirect connections over direct ones when the pair is disconnected.
- **K1 (AB)** in step 8 removes **BC** (not AB), indicating that the effect can target unrelated tracks when the pair is directly connected.

**Conclusion:**
Pressing a button toggles the presence of tracks connected to the inspection pair's stations, with the exact track chosen based on the pair's pre-press relationship. Direct connections add the inspection pair's track; indirect or disconnected pairs may remove or add tracks linked to one station. This skill applies to trajectory H19 and similar states.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill for Button Actions

**Supported Rules:**
- **K3 (BE):**  
  - **Disconnected (no direct/indirect path):** Adds the direct track **BE**.  
  - **Direct (track exists):** Removes the track **BE**.  
  *Evidence:* Steps 3 (removed BE when direct), 8 (added BE when disconnected).

- **K1 (AB):**  
  - **Disconnected (no direct/indirect path):** Adds the direct track **AB**.  
  *Evidence:* Step 5 (added AB when disconnected).  
  - **Indirect (connected via other stations):** Action is **untested** (no consistent rule observed).  

- **K2 (CD):**  
  - **Disconnected (no direct/indirect path):** Adds a track **connected to D** (e.g., **DE** in Step 1).  
  - **Direct (track exists):** Adds a track **connected to C** (e.g., **BC** in Step 6).  
  *Evidence:* Steps 1 (added DE when CD was disconnected), 6 (added BC when CD was direct).  

**Unresolved Cases:**  
- K1's behavior when the inspection pair (AB) is **indirect** (e.g., Step 2) is **untested**; the action (adding CD) does not align with the inspection pair or its relationship.  
- K2's edits (e.g., DE, BC) are **not the inspection pair (CD)** but are **connected to one of its stations**. This suggests a rule involving **station-specific edits**, but it is **not fully validated** due to limited data.  

**Applicability:**  
- Rules for **K3** and **K1 (disconnected)** are **confirmed** by trajectory H20.  
- Rules for **K2** are **tentative** and require further validation.  

**Trajectory ID:** H20  
**Observations:**  
- K3 toggles BE based on its relationship (direct/disconnected).  
- K1 adds AB when disconnected but has no observed rule for indirect cases.  
- K2 adds tracks connected to C or D, depending on CD's state.
</trajectory_skill>