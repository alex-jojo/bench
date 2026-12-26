<trajectory_skill id="H01">


### Provisional Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H01:**

1. **K2 (CD):**
   - **Direct (CD present):** Removes CD.  
     *(Step 1: Initial tracks include CD → removed after K2.)*
   - **Disconnected (C and D not connected):** Adds BC.  
     *(Step 2: C and D disconnected → BC added after K2.)*
   - **Indirect (C and D connected via E):** Removes AD.  
     *(Step 4: C-D connected via E → AD removed after K2.)*

2. **K3 (BE):**
   - **Indirect (B and E connected via C):** Adds DE.  
     *(Step 3: B-E connected via C → DE added after K3.)*
   - **Disconnected (B and E not connected):** Adds BE.  
     *(Step 6: B and E disconnected → BE added after K3.)*

3. **K1 (AB):**
   - **Disconnected (A and B not connected):** Removes CE.  
     *(Step 5: A-B disconnected → CE removed after K1.)*

**Applicability:**  
These rules apply when the inspection pair’s stations (e.g., CD for K2) are in the specified relationship (direct, indirect, disconnected) **before** the button press. The edit targets a track related to the inspection pair’s stations (e.g., AD for K2 when C-D are indirectly connected).

**Unresolved Cases:**  
- The action for K1 when AB is **direct** or **indirect** is untested.  
- For K2, the choice of track to add/remove (e.g., BC vs. AD) may depend on other factors not captured here.  
- No evidence for K2’s behavior when C-D are **indirect** but not via E.  

**Evidence:**  
- Trajectory H01 confirms the above rules for K2 (Steps 1, 2, 4), K3 (Steps 3, 6), and K1 (Step 5).  
- Failed reward indicates these steps did not achieve the goal, but individual actions may still align with the inferred rules.
</trajectory_skill>

<trajectory_skill id="H02">


```markdown
### Provisional Skill for Trajectory H02

**Supported Rules:**
- **K1 (AB pair):**
  - If the relationship between A and B is *indirect* (before Step 1), **add AB**.
  - If the relationship between A and B is *direct* (before Step 4), **add CD**.
- **K2 (CD pair):**
  - If the relationship between C and D is *disconnected* (before Step 2), **add BC**.
- **K3 (BE pair):**
  - If the relationship between B and E is *direct* (before Step 3), **remove AE**.

**Applicability:**
- These rules are derived from the single trajectory H02, where each button press corresponds to a specific edit based on the pre-press relationship of its inspection pair.
- The edits target tracks not always matching the inspection pair (e.g., K2 adds BC instead of CD).

**Unresolved Cases:**
- No evidence for K1's behavior when AB is *disconnected* (not observed in H02).
- No evidence for K2's behavior when CD is *indirect* or *direct*.
- No evidence for K3's behavior when BE is *indirect* or *disconnected*.

**Observations:**
- Trajectory H02 confirms the above rules (Steps 1–4).
- The terminal reward (1) indicates the goal was reached within the budget, validating the edits as part of the solution path.
```
</trajectory_skill>

<trajectory_skill id="H03">


## Skill: Button Actions Based on Inspection Pair Relationships

**Rules Observed:**
- **K1 (AB):**
  - *Disconnected*: Remove AC (Trajectory H03, Step 3).
  - *Indirect*: Add AB (Trajectory H03, Step 5).
  - *Direct*: Add CD (Trajectory H03, Step 6).
- **K2 (CD):**
  - *Direct*: Remove CD (Trajectory H03, Step 1).
  - *Indirect*: Remove AD (Trajectory H03, Step 2).
  - *Disconnected*: Add BC (Trajectory H03, Step 4).
- **K3 (BE):**
  - *Indirect*: Add DE (Trajectory H03, Step 7).

**Unresolved Cases:**
- No other instances of K1/CD in different relationships.
- K3's rules only tested once.
- Potential variations in edit targets for same button/relationship not observed.

**Applicability:**
- These rules apply to the given trajectory H03.
- Further testing needed to confirm consistency across different states.
</trajectory_skill>

<trajectory_skill id="H04">


```markdown
**Skill: Button Press Effects Based on Inspection Pair Relationships**

- **K1 (AB):**
  - **Disconnected (AB):** Remove CE (observed in H04, step 2).
  - **Indirect (AB):** Add AB (observed in H04, step 5).
  - **Direct (AB):** Add CD (observed in H04, step 8).
- **K2 (CD):**
  - **Direct (CD):** Remove CD (observed in H04, step 1).
  - **Disconnected (CD):** Add BC (observed in H04, step 3).
  - **Indirect (CD):** Remove AD (observed in H04, step 6).
- **K3 (BE):**
  - **Disconnected (BE):** Add BE (observed in H04, step 4).
  - **Direct (BE):** Remove BE (observed in H04, step 7).

**Unresolved Cases:**  
- K3's effect when BE is **indirectly connected** (no evidence in H04).  
- No other untested scenarios for K1 or K2.  

**Supported by:** Trajectory H04.  
```
</trajectory_skill>

<trajectory_skill id="H05">


**Skill:**  
- **K3** toggles the **BE** track: adds it if BE is disconnected (e.g., step H05-2), removes it if BE is direct (step H05-5).  
- **K2** removes **CD** if CD is direct (step H05-3). When CD is disconnected, the effect is uncertain (step H05-4 added **BC** instead of CD).  
- **K1** removes a track connected to **A** or **B** when AB is disconnected (step H05-1 removed **CE**, connected to **E** via **AE**).  

**Evidence:**  
- K3's behavior aligns with direct/indirect checks on **BE** (steps H05-2, H05-5).  
- K2's removal of **CD** when direct (step H05-3) is confirmed, but its action when disconnected (step H05-4) contradicts expectations.  
- K1's removal of **CE** in step H05-1 suggests targeting a track connected to **A** (via **AE**), though this is not fully consistent with other rules.  

**Unresolved:**  
- K2's action when **CD** is disconnected may depend on other factors (e.g., existing connections to **C**).  
- K1's target track selection when **AB** is disconnected requires further examples to confirm a pattern.
</trajectory_skill>

<trajectory_skill id="H06">


### Provisional Skill for Button Actions

**Supported Rules:**

- **K1 (AB):**
  - When **A-B** are **indirectly connected** (e.g., via C), **add AB**.
  - When **A-B** are **directly connected**, **add DE**.
  - *Evidence*: Trajectory H06, steps 1 (added AB) and 4 (added DE).

- **K2 (CD):**
  - When **C-D** are **directly connected**, **remove CD**.
  - When **C-D** are **indirectly connected** (e.g., via A), **remove AD**.
  - *Evidence*: Trajectory H06, steps 2 (removed CD) and 3 (removed AD).

- **K3 (BE):**
  - When **B-E** are **indirectly connected** (e.g., via C), **add DE**.
  - *Evidence*: Trajectory H06, step 5 (added DE).

**Unresolved Cases:**
- No evidence for K1 when **A-B** are **disconnected** (no route exists).
- No evidence for K2 when **C-D** are **disconnected**.
- No evidence for K3 when **B-E** are **directly connected** or **disconnected**.

**Observations from H06:**
- K1 toggles tracks based on A-B connectivity, but the target (AB or DE) depends on the relationship.
- K2 removes CD or AD based on C-D connectivity.
- K3 adds DE when B-E are indirectly connected, but the target (DE) is unrelated to BE. This suggests a possible dependency on other stations (e.g., E's connections).

**Conclusion:**
The skill prioritizes actions based on the inspection pair's relationship (direct/indirect) and applies specific edits. However, untested scenarios (e.g., disconnected pairs, different edit targets for K3) require further data to confirm.
</trajectory_skill>

<trajectory_skill id="H07">


### Provisional Skill for Instance H07

**Rules Observed:**

- **K3 (BE):**  
  - If the relationship between **B and E** is **disconnected**, pressing **K3** **adds** the track **BE** (e.g., Step 1 of H07).  
  - If the relationship between **B and E** is **direct**, pressing **K3** **removes** the track **BE** (e.g., Step 3 of H07).  

- **K1 (AB):**  
  - If the relationship between **A and B** is **indirect**, pressing **K1** **adds** the track **AB** (e.g., Step 2 of H07).  
  - If the relationship between **A and B** is **direct**, the effect is **uncertain** (e.g., Step 4 of H07 shows **K1** added **CD** instead of removing **AB**, which does not align with prior patterns).  

**Unresolved Cases:**  
- The action of **K1** when the relationship is **direct** (e.g., Step 4 of H07) may involve an **untested possibility** (e.g., adding **CD**). This outcome is **not ruled out** by existing evidence but requires further data to confirm.  

**Applicability:**  
- Rules for **K3** are supported by **H07 Steps 1 and 3**.  
- Rules for **K1** (adding **AB** when indirect) are supported by **H07 Step 2**.  
- **H07 Step 4** introduces ambiguity for **K1** when the relationship is **direct**.  

**Conclusion:**  
Press **K3** to toggle **BE** based on the **B-E** relationship (add/remove). Press **K1** to add **AB** when **A-B** is indirect. The effect of **K1** when **A-B** is direct is **not yet determined**.  

---  
*Evidence: H07 Steps 1–4*
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Button Press Effects Based on Inspection Pair Relationship

**Rule:**  
For each button press, determine the relationship (direct, indirect, disconnected) between the inspection pair's stations in the **before** state. Apply the following edits:  
- **If direct:** Remove the inspection pair's track.  
- **If disconnected or indirect:** Add the inspection pair's track.  

**Evidence:**  
- **K2 (CD):**  
  - Step 3: Direct (CD exists) → Remove CD.  
  - Step 7: Disconnected (CD absent, no path) → Add CD.  
- **K3 (BE):**  
  - Step 2: Disconnected (BE absent) → Add BE.  
- **K1 (AB):**  
  - Step 4: Indirect (A-E-B path) → Add AB.  

**Unresolved Case:**  
Step 1 (K1, AB disconnected): Expected to add AB, but CE was removed instead. This contradicts the rule and may indicate an untested edge case or data inconsistency.  

**Conclusion:**  
The rule holds for most cases, but further data is needed to clarify Step 1. For now, prioritize adding/removing the inspection pair's track based on its pre-press relationship.  

**Trajectory IDs:** H08 (Steps 2, 3, 4, 7).
</trajectory_skill>

<trajectory_skill id="H09">


```markdown
### Provisional Skill for Button Actions

**Supported Rules:**
- **K1 (AB):** If A and B are **indirectly connected** (e.g., via E), pressing K1 **adds AB**.  
  - *Evidence:* Step 4 (trajectory H09): Before press, A and B were indirectly connected (A-E-B). Pressing K1 added AB.

- **K2 (CD):** If C and D are **directly connected** (CD present), pressing K2 **removes CD**.  
  - *Evidence:* Step 2 (trajectory H09): CD was present (direct). Pressing K2 removed CD.

- **K3 (BE):** If B and E are **disconnected** (no path), pressing K3 **adds BE**.  
  - *Evidence:* Step 3 (trajectory H09): B and E had no path (disconnected). Pressing K3 added BE.

**Unresolved Cases:**
- **K3 (BE):** When B and E are **indirectly connected** (e.g., B-C-D-A-E), pressing K3 **adds DE** (not BE).  
  - *Evidence:* Step 1 (trajectory H09). This behavior is untested in other states but observed here.
- **K3 (BE):** When B and E are **directly connected** (BE present), pressing K3 **adds CD** (unrelated to BE).  
  - *Evidence:* Step 6 (trajectory H09). This may be an edge case or unrelated to the inspection pair.

**Conclusion:**  
The rules for K1 and K2 are strongly supported by the evidence. For K3, the rule to add BE when BE is disconnected is confirmed, but other actions (e.g., adding DE or CD) require further testing. Avoid assuming these are universal unless additional data confirms them.
```
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Instance H10

**Observed Rules:**

1. **K2 (CD):**
   - **If the inspection pair (C, D) is *direct* (track CD exists):**  
     Pressing K2 **removes CD** (e.g., step 7: CD was present before the press and was removed afterward).
   - **If the inspection pair (C, D) is *indirect* (connected via other stations):**  
     Pressing K2 **removes a track that connects one of the pair to another station**, breaking the indirect connection (e.g., step 1: removed AD, disconnecting C from A and D; step 3: removed CE, altering the path between C and D).

2. **K1 (AB):**
   - **If the inspection pair (A, B) is *indirect* (no direct track but connected via other stations):**  
     Pressing K1 **adds the direct track AB** (e.g., step 4: added AB when A and B were connected via C).

**Unresolved Cases:**
- **K1 (AB) when the relationship is *disconnected* (no path):**  
  Step 2 shows pressing K1 removed AC (not AB), which contradicts the hypothesis. This suggests the rule for K1 may vary depending on the exact relationship (e.g., whether the pair is disconnected vs. indirectly connected).  
- **K3 (BE):**  
  Only one press (step 6) is observed, where BE was indirectly connected (via C), and pressing K3 added DE. The effect on BE’s relationship is unclear. This action may not directly target BE but instead modifies another part of the map.

**Evidence Summary:**  
- **K2** reliably toggles the CD track or disrupts indirect paths between C and D.  
- **K1** adds AB when A and B are indirectly connected, but its behavior when disconnected remains untested.  
- **K3** lacks sufficient data to define a rule.  

**Trajectory IDs:**  
- Confirmed rules from steps 1, 3–7 (K2), and step 4 (K1).  
- Unclear behavior in step 2 (K1) and step 6 (K3).
</trajectory_skill>

<trajectory_skill id="H11">


### Provisional Skill: Button Press Effects from Trajectory H11

**Observed Rules from Trajectory H11:**
1. **K1 (AB):**  
   - *When AB is direct (always true if AB exists)* → **Add CD**.  
   - *Evidence:* Step 5 added CD when AB was direct.  

2. **K2 (CD):**  
   - *When CD is direct* → **Remove CD**.  
     - *Evidence:* Step 2 removed CD after it was direct.  
   - *When CD is indirect* → **Remove AD**.  
     - *Evidence:* Step 3 removed AD when CD was indirectly connected (via C-E-D).  

3. **K3 (BE):**  
   - *When BE is indirect* → **Add DE**.  
     - *Evidence:* Step 1 added DE when BE was indirectly connected (via B-A-D-C-E).  
   - *When BE is disconnected* → **Add BE**.  
     - *Evidence:* Step 4 added BE when B and E had no connection.  

**Applicability:**  
- These rules apply to the specific states in H11. For example, K2’s effect on AD (when CD is indirect) is untested in other scenarios.  
- K1’s rule (adding CD) assumes AB is always direct; no evidence exists for K1 when AB is disconnected.  

**Unresolved Cases:**  
- **K2 when CD is disconnected:** Not observed (CD was never disconnected in H11).  
- **K1 when AB is disconnected:** Not tested (AB was always present in H11).  
- **K3 when BE is direct:** No evidence (BE was never direct in H11).  

**Conclusion:**  
The trajectory H11 confirms that button actions modify tracks based on the inspection pair’s pre-press relationship. However, rules are provisional and limited to the observed states. Further data is needed to generalize beyond this trajectory.  

---  
**Cited Trajectory:** H11  
**Key Observations:**  
- K2 removes CD (direct) or AD (indirect).  
- K3 adds DE (indirect BE) or BE (disconnected BE).  
- K1 adds CD when AB is direct.
</trajectory_skill>

<trajectory_skill id="H12">


### Skill:  
**Pressing K1 (AB) adds the direct track AB when A and B are indirectly connected (e.g., via E and C).**  

#### Evidence:  
- **Trajectory H12, Step 3**:  
  - Before: Tracks `["AE", "BC", "CE"]` → A-B are indirectly connected (A-E-C-B).  
  - Press K1 (AB): Adds `AB` (direct track).  

#### Unresolved Cases:  
- **K2 (CD)** and **K3 (BE)** show inconsistent edits (e.g., removing AD or adding BC/DE) depending on the pre-press relationship, but no clear rule is supported by the data.  
- **K2** in disconnected states (e.g., Step 2) added `BC` (unrelated to CD), which may indicate a different or untested rule.  

#### Applicability:  
- This rule applies only to **K1** when the inspection pair (AB) is **indirectly connected**. Other buttons require further observation.  

#### Note:  
- A single example (Step 3) supports this rule, but it cannot be generalized to "always" or "never" without more data.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H13:**

1. **K3 (BE) Button:**
   - **Disconnection (B-E disconnected):** Pressing K3 **adds BE** (Step 5).  
     *Observation:* When B and E are disconnected, the button adds the direct track BE.
   - **Indirect Connection (B-E connected via C):** Pressing K3 **adds DE** (Step 2).  
     *Observation:* When B-E are indirectly connected, the button adds a track (DE) that connects E to another station (D), possibly aiding the goal.

2. **K2 (CD) Button:**
   - **Disconnection (C-D disconnected):** Pressing K2 **adds BC** (Step 1).  
     *Observation:* When C-D are disconnected, the button adds a track (BC) connecting C to a new station (B).
   - **Indirect Connection (C-D connected via E):** Pressing K2 **removes AD** (Step 3).  
     *Observation:* When C-D are indirectly connected, the button removes a track (AD) unrelated to the inspection pair.

3. **K1 (AB) Button:**
   - **Disconnection (A-B disconnected):** Pressing K1 **removes CE** (Step 4).  
     *Observation:* When A-B are disconnected, the button removes a track (CE) unrelated to the inspection pair.

**Applicability and Unresolved Cases:**
- These rules apply **only to the observed states** in trajectory H13. For example, K3’s effect on indirect B-E connections (adding DE) and K2’s removal of AD when C-D are indirectly connected are specific to this context.
- **Untested possibilities** include whether K2 would add CD when C-D are disconnected (contrary to Step 1) or if K1’s removal of CE is a general rule for disconnection.
- No evidence rules out alternative explanations, as the single trajectory does not confirm universal behavior.

**Cited Trajectory:**  
- **H13:**  
  - Step 1 (K2, CD disconnected → add BC)  
  - Step 2 (K3, BE indirect → add DE)  
  - Step 3 (K2, CD indirect → remove AD)  
  - Step 4 (K1, AB disconnected → remove CE)  
  - Step 5 (K3, BE disconnected → add BE)
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Instance H14

**Supported Rules:**
1. **K3 (BE):** When the inspection pair (B, E) is **disconnected**, the button **adds** the track **BE**.  
   - *Evidence:* Step 3 (trajectory H14): Before pressing K3, B and E were disconnected. After the press, BE was added.

2. **K1 (AB):**  
   - **If the relationship is disconnected (A and B have no route):** The button **removes a track** connected to one of the stations (e.g., CE in Step 2).  
   - **If the relationship is indirect (A and B are connected via other stations):** The button **adds** the track **AB**.  
   - *Evidence:*  
     - Step 2: A and B were disconnected → CE (connected to A via E) was removed.  
     - Step 4: A and B were indirectly connected (via E) → AB was added.  

**Unresolved Cases:**
- **K1 (AB) when the relationship is direct (AB is already present):** The button added **CD** (inspection pair for K2), which is unrelated to AB. This contradicts the pattern and requires further data to clarify.  
- **K2 (CD):** Only one interaction was observed (Step 1). When the relationship between C and D was **indirect** (connected via E-A-D), the button removed **AD**. The rule for K2 is unclear and needs more evidence.

**Alternative Explanations:**  
- The button may target tracks connected to the inspection pair’s stations (e.g., removing CE in Step 2, which connects to A).  
- The effect of K1 may depend on the number of existing tracks or other state variables not captured here.  

**Trajectory IDs Cited:**  
- H14 (Steps 2–5).  

This skill captures the observed patterns but acknowledges unresolved edge cases.
</trajectory_skill>

<trajectory_skill id="H15">


```markdown
### Provisional Skill: Button Press Effects Based on Inspection Pair Relationship

**Supported Rules:**
- **K1 (AB):**  
  - If AB is **disconnected**, remove a track connected to E (e.g., CE in `H15` step 1).  
  - If AB is **indirect** (A-E-B), add AB (e.g., `H15` step 4).  
- **K2 (CD):**  
  - If CD is **direct**, remove CD (e.g., `H15` step 2).  
  - If CD is **disconnected**, add BC (e.g., `H15` step 6).  
- **K3 (BE):**  
  - If BE is **disconnected**, add BE (e.g., `H15` step 3).  
  - If BE is **direct**, remove a track connected to E (e.g., AE in `H15` step 5).  

**Applicability:**  
- The edit targets the inspection pair track if the relationship is **disconnected** or **direct**.  
- For **indirect** relationships, the inspection pair track is added (e.g., K1 in step 4).  

**Unresolved Cases:**  
- **K3 (BE)**: When BE is direct, the edit removes a non-inspection pair track (AE in step 5). This may depend on other map state factors not captured by the inspection pair relationship alone.  
- **K2 (CD)**: Adding BC in step 6 (disconnected CD) is not the inspection pair track, but the only track involving C or D in the map.  

**Evidence:**  
- `H15` steps 1–6 confirm the rules for K1, K2, and K3 under different relationships.  
- Failed steps are not present, so untested possibilities (e.g., K3 removing BE when direct) remain unresolved.
```
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill for Trajectory H16

**Supported Rules:**
- **K3 (BE):**
  - *If BE is indirect (connected via other stations), add DE.*  
    (Observed in Step 1: BE was indirectly connected via C; DE was added.)
  - *If BE is disconnected, add BE.*  
    (Observed in Step 4: BE was disconnected; BE was added.)

- **K2 (CD):**
  - *If CD is direct (track exists), remove CD.*  
    (Observed in Step 3: CD was present and removed.)

- **K1 (AB):**
  - *If AB is disconnected (no route exists), remove CD.*  
    (Observed in Step 2: AB was disconnected; CD was removed.)

**Unresolved Cases:**
- The effect of **K1** when AB is direct or indirectly connected (e.g., A–B via other stations) is untested.
- The effect of **K2** when CD is indirect or disconnected is untested.
- The effect of **K3** when BE is directly connected (track BE exists) is untested.

**Evidence:**
- Trajectory H16 (Steps 1–4) confirms the above rules with observed edits.  
- No conflicting evidence is present in this trajectory.  

**Note:** These rules apply only to the observed states and relationships. Further testing is required to confirm generalizability.
</trajectory_skill>

<trajectory_skill id="H17">


### Provisional Skill for Instance

**Button K1 (AB):**  
- If the relationship between A and B is **indirect**, press K1 to **add** the track **AB**.  
- If the relationship is **direct**, press K1 to **add** the track **CD** (observed once; requires further confirmation).  

**Button K2 (CD):**  
- If the relationship between C and D is **disconnected**, press K2 to **add** the track **BC**.  

**Button K3 (BE):**  
- If the relationship between B and E is **disconnected**, press K3 to **add** the track **BE**.  
- If the relationship is **direct**, press K3 to **remove** the track **AE** (observed once; requires further confirmation).  

**Evidence:**  
- **K3 (BE)**: Trajectory H17 Step 2 (disconnected → add BE), Step 4 (direct → remove AE).  
- **K1 (AB)**: Trajectory H17 Step 5 (indirect → add AB), Step 6 (direct → add CD).  
- **K2 (CD)**: Trajectory H17 Step 3 (disconnected → add BC).  

**Unresolved Cases:**  
- K1’s behavior when the relationship is **disconnected** (e.g., Step 1: removed CE) is inconsistent and untested.  
- K1 and K2’s actions when relationships are **direct** or **indirect** beyond observed steps are unconfirmed.  

**Rule Applicability:**  
- Confirmed rules (e.g., K3’s disconnected → add BE) are supported by multiple observations.  
- Other rules (e.g., K1’s direct → add CD) are based on single steps and remain tentative.  

**Trajectory ID:** H17.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill

**Rule**:  
For each button press, the action depends on the pre-press relationship between the inspection pair:  
- **Direct**: Remove the inspection pair's track.  
- **Disconnected**: Add the inspection pair's track.  
- **Indirect**: Add the inspection pair's track.  

**Evidence**:  
- **K2 (CD)**:  
  - Step 2: CD was **direct** → removed CD.  
  - Step 7: CD was **disconnected** → added BC (contradicts rule; unresolved case).  
- **K3 (BE)**:  
  - Step 3: BE was **disconnected** → added BE.  
- **K1 (AB)**:  
  - Step 5: AB was **indirect** (A-E-B) → added AB.  
  - Step 1: AB was **disconnected** → removed CE (unresolved case).  

**Unresolved Cases**:  
- Step 1 (K1, disconnected AB) and Step 7 (K2, disconnected CD) deviate from the rule. These may involve context-dependent edits or alternative rules not captured by the trajectory.  

**Conclusion**:  
The supported rule applies to most cases, but exceptions suggest the edit target may vary based on the map state. Further data is needed to resolve inconsistencies.  

**Trajectory ID**: H18  
**Observations**:  
- K2 removes direct CD, adds BE when disconnected.  
- K3 adds BE when disconnected.  
- K1 adds AB when indirect.  
- Unresolved: K1 removes CE when disconnected, K2 adds BC when disconnected.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Observed Rules from Trajectory H19:**

1. **K1 (AB):**
   - **If AB is disconnected:** Removes a track (e.g., CE in step 1 of H19).
   - **If AB is indirect:** Adds AB (step 4 of H19).
   - **If AB is direct:** Adds CD (step 5 of H19).

2. **K2 (CD):**
   - **If CD is direct:** Removes CD (step 7 of H19).
   - **If CD is indirect:** Removes a connecting track (e.g., AD in step 2 of H19).
   - **If CD is disconnected:** Adds a connecting track (e.g., BC in step 3 of H19).

3. **K3 (BE):**
   - **If BE is indirect:** Adds DE (step 6 of H19).

**Unresolved Cases:**
- The exact track removed/added when AB is disconnected (e.g., CE in step 1) is not consistently defined. Other possibilities (e.g., removing AD or AE) remain untested.
- For K2, the choice of which connecting track to remove (e.g., AD in step 2) is not fully specified; alternative tracks (e.g., AC) are not ruled out.
- K3's rule (adding DE) is supported by one observation but lacks confirmation for other scenarios (e.g., direct or disconnected BE).

**Application:**
- Use the above rules to predict edits based on the inspection pair's pre-press relationship. For unresolved cases, prioritize tested actions (e.g., K2 removes CD when direct) and treat others as unconfirmed.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Toggle Inspection Pair Track or Add Alternatives Based on Relationship

**Rules:**
- **K1 (AB):**  
  - If **AB is disconnected** (no direct track), **add AB**.  
  - If **AB is direct** (track exists), **add CD**.  
  *(Observed in steps 3 and 4 of trajectory H20.)*  

- **K2 (CD):**  
  - **Toggle CD**: If CD exists, remove it; if not, add it.  
  *(Observed in steps 6 (removal) and step 4 (addition via K1, but likely a misclassification).)*  

- **K3 (BE):**  
  - **Toggle BE**: If BE exists, remove it; if not, add it.  
  *(Observed in steps 1 (addition) and 5 (removal).)*  

**Applicability:**  
- Rules apply to the **inspection pair's relationship** (direct/indirect/disconnected).  
- **K1** has an exception: when AB is direct, it adds **CD** instead of toggling AB.  

**Unresolved Cases:**  
- Step 2 of H20 (K2 press) removes **AD** instead of toggling **CD**, contradicting the toggle rule. This may indicate a data error or an untested edge case.  

**Evidence:**  
- Trajectory H20 steps 1, 3–6 support the toggle/add rules for K2/K3 and K1’s AB/CD behavior.  
- Step 2’s inconsistency remains unexplained.  

**Conclusion:**  
Press buttons to toggle their inspection pair’s track or add alternatives based on the pair’s pre-press relationship. Prioritize tested rules over ambiguous cases.
</trajectory_skill>