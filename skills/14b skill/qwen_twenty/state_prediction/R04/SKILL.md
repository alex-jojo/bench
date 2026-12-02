<trajectory_skill id="H01">


### Skill: Button Press Effects on Track Map

**Supported Rules:**
- **K1 (AB):**  
  - **Adds AB** if not present (e.g., step 1).  
  - **Removes AB** if present (e.g., step 6).  
  - **Adds CE** when AB is present (step 2), but this effect is unconfirmed due to lack of prior evidence.  

- **K3 (BE):**  
  - **Removes BE** if present (step 3).  
  - **Adds AC** if BE is not present (step 4).  

- **K2 (CD):**  
  - **Removes AB** when CD is present (step 5), which contradicts the inspection pair (CD).  

**Applicability:**  
- **K1** toggles AB directly when it is present or absent (steps 1 and 6). The addition of CE in step 2 remains unexplained and untested.  
- **K3** toggles BE (step 3) and adds AC when BE is absent (step 4), suggesting a possible secondary effect.  
- **K2** appears to remove AB in step 5, which is unrelated to its inspection pair (CD), indicating an untested or inconsistent behavior.  

**Unresolved Cases:**  
- The addition of CE in step 2 (K1 press) lacks a clear rule.  
- K2's effect on AB in step 5 is inconsistent with its inspection pair (CD).  

**Evidence from Trajectory H01:**  
- K1: Steps 1 (adds AB) and 6 (removes AB) confirm direct toggling of AB.  
- K3: Steps 3 (removes BE) and 4 (adds AC) suggest conditional effects.  
- K2: Step 5 (removes AB) contradicts its inspection pair (CD).  

**Conclusion:**  
The primary rule for **K1** is to toggle AB. **K3** toggles BE and may add AC when BE is absent. **K2** exhibits inconsistent behavior, requiring further testing.
</trajectory_skill>

<trajectory_skill id="H02">


### Provisional Skill for Instance

**Skill:**  
Each button press toggles the presence of the track between its assigned pair.  
- **K1 (AB):** Adds/removes the AB track.  
- **K2 (CD):** Adds/removes the CD track.  
- **K3 (BE):** Adds/removes the BE track.  

**Evidence:**  
- **K1:** In trajectory H02, pressing K1 adds AB when it was absent (step 2).  
- **K3:** Pressing K3 removes BE when present (step 1) and adds BE when absent (expected in step 4, though the recorded after-state shows DE instead, which may be an error).  
- **K2:** Pressing K2 removes CD when it was absent (step 3), conflicting with the toggle logic. This inconsistency suggests potential data errors or untested edge cases.  

**Unresolved Cases:**  
- The step 4 action (K3) adds DE instead of BE, contradicting the inspection pair. This may indicate a data error or an untested rule where K3 affects a different track under specific conditions.  
- The K2 action in step 3 removes CD when it was absent, violating the toggle logic. This requires further validation.  

**Applicability:**  
The skill holds for K1 and K3 based on consistent toggling in the trajectory. K2's behavior is uncertain due to the observed contradiction.
</trajectory_skill>

<trajectory_skill id="H03">


### Skill for Button Actions in Trajectory H03

**Observed Rules:**

1. **K3 (BE) toggles the BE track when it is direct or indirect**, but in this instance, it also **adds AC** when BE is indirectly connected (step 2). This suggests a possible **addition of an unrelated track** (AC) when BE is indirectly connected, though this deviates from the expected behavior based on inspection_pairs.

2. **K2 (CD)** removes **BD** in step 3, despite CD being the assigned pair. This implies a **removal of a track connected to D** (BD), possibly due to the CD pair being disconnected or indirect.

3. **K1 (AB)** removes **DE** in step 5, indicating a **removal of a track connected to E** (DE), even though AB is the assigned pair.

**Unresolved Cases:**
- The button actions do not consistently affect the assigned pair's track (e.g., K3 adds AC instead of BE in step 2).
- The relationship classification (direct/indirect/disconnected) does not fully determine the edit, as unrelated tracks are modified.

**Supported Rules:**
- **K3 (BE)** adds **AC** when BE is indirectly connected (step 2).
- **K2 (CD)** removes **BD** when CD is disconnected (step 3).
- **K1 (AB)** removes **DE** when AB is disconnected (step 5).

**Untested Possibilities:**
- Whether K3 always adds AC when BE is indirect.
- Whether K2 always removes BD when CD is disconnected.

**Evidence from Trajectory H03:**
- Step 2: K3 adds AC when BE is indirectly connected.
- Step 3: K2 removes BD when CD is disconnected.
- Step 5: K1 removes DE when AB is disconnected.

**Conclusion:**
This instance shows that button presses may affect unrelated tracks based on the state of the assigned pair, but the exact rules are not fully determined. Further data is needed to confirm consistent behavior.
</trajectory_skill>

<trajectory_skill id="H04">


### Provisional Skill for Instance H04

**Supported Rules:**
- **K1 (AB):** Pressing K1 toggles the track between A and B.  
  - *Evidence:* In step 5, pressing K1 (when AB was not present) added AB. In step 7, pressing K1 (when AB was present) removed it (though the after state shows AB still present, this may reflect an inconsistency or unobserved edge case).
- **K2 (CD):** Pressing K2 toggles the track between C and D.  
  - *Evidence:* In step 4, pressing K2 (when CD was not present) added CD. In step 1, pressing K2 (when CD was not present) failed to add CD (conflict; see below).
- **K3 (BE):** Pressing K3 toggles the track between B and E.  
  - *Evidence:* In step 6, pressing K3 (when BE was not present) failed to add BE instead adding AC (conflict; see below).

**Unresolved Cases:**
- **Step 1 (K2):** Pressing K2 (CD) when CD was absent removed BD instead of adding CD. This contradicts the expected toggle behavior for CD and suggests either an error in the trajectory or an untested rule (e.g., button press affects a different track under specific conditions).
- **Step 2 (K3):** Pressing K3 (BE) when BE was absent added DE instead of BE. This indicates a deviation from the expected toggle behavior for BE.
- **Step 3 (K1):** Pressing K1 (AB) when AB was absent removed AD instead of adding AB. This further suggests inconsistencies in the observed effects.

**Applicability:**
- The rules for K1 and K2 are supported by at least one consistent observation (steps 5 and 4, respectively). K3 lacks consistent evidence due to conflicting results.
- The skill assumes that button presses toggle the track for the assigned pair unless contradicted by explicit evidence (e.g., steps 1, 2, 3, 6, 7).

**Untested Possibilities:**
- The button press may affect other tracks under specific conditions (e.g., if the pair’s track is already present or if other tracks exist).
- The trajectory may contain errors or edge cases not covered by the observed steps.

**Conclusion:**
The most supported rule is that pressing a button toggles the track for its assigned pair (K1: AB, K2: CD, K3: BE). However, some steps contradict this, indicating unresolved variability or data inconsistencies. Further testing is needed to confirm these rules.
</trajectory_skill>

<trajectory_skill id="H05">


### Provisional Skill for Instance

**Skill:**  
- **K1 (AB):** Adds the track AB if it is not present (directly connects A and B).  
- **K2 (CD):** Toggles the track CD (removes if present, adds if absent).  
- **K3 (BE):** Adds the track DE if B and E are disconnected (indirect or disconnected), and removes BE if present (direct).  

**Observations from Trajectory H05:**  
1. **K3 (BE) in Step 1:** B and E were directly connected (BE present). Pressing K3 removed BE, aligning with the rule to remove direct connections.  
2. **K3 (BE) in Step 2:** B and E were disconnected (no direct/indirect path). Pressing K3 added **DE** (not BE), suggesting an untested possibility (adding a track between D and E instead of BE). This contradicts the expected toggle of BE, but the data shows DE added.  
3. **K3 (BE) in Step 3:** B and E were indirectly connected (via D). Pressing K3 added **AC**, which is unrelated to BE or DE, indicating an unresolved inconsistency in the rule.  
4. **K1 (AB) in Step 4:** AB was absent; pressing K1 added AB, consistent with the rule.  
5. **K2 (CD) in Steps 5–6:** Toggled CD (removed then added), consistent with the toggle rule.  
6. **K1 (AB) in Step 7:** Added **CE** (unrelated to AB), suggesting an untested possibility.  
7. **K2 (CD) in Step 8:** Removed AB (unrelated to CD), indicating a potential error in the data or a rule not yet tested.  

**Unresolved Cases:**  
- The effect of K3 (BE) when B and E are disconnected (Step 2) added **DE** instead of BE, which is not explained by the inspection pair.  
- K1 (AB) and K2 (CD) sometimes added tracks unrelated to their inspection pairs (e.g., CE, DE).  

**Supported Rules (from tested cases):**  
- K1 adds AB if absent.  
- K2 toggles CD.  
- K3 removes BE if present (direct).  

**Unconfirmed Hypotheses:**  
- K3 may add tracks like DE when B and E are disconnected (Step 2).  
- K1/K2 may add other tracks under certain conditions, but this requires further testing.  

**Conclusion:**  
The skill is partially supported by tested cases (K1, K2), but K3's behavior in Step 2 and other steps (adding DE, CE) remains unexplained. Further data is needed to confirm or rule out these possibilities.
</trajectory_skill>

<trajectory_skill id="H06">


### Skill: Button Press Effects Based on Station Relationships

**Observed Rules:**
1. **K3 (BE) Button:**
   - If **B and E are disconnected** (no route exists), pressing K3 **adds DE**.
   - If **B and E are indirectly connected** (via other stations), pressing K3 **adds AC**.

2. **K1 (AB) Button:**
   - If **A and B are directly connected** (track AB exists), pressing K1 **adds CE**.

3. **K2 (CD) Button:**
   - If **C and D are directly connected** (track CD exists), pressing K2 **removes AB**.

**Applicability:**
- These rules apply to the observed trajectory **H06**. The effects depend on the **pre-press relationship** (direct/indirect/disconnected) between the inspection pair for each button.
- For example, **K3** toggles different tracks depending on whether **B and E** are disconnected or indirectly connected.

**Unresolved Cases:**
- No evidence yet confirms whether **K3** would remove DE or AC in different states (e.g., if B and E are directly connected).
- The behavior of **K1** and **K2** under other relationships (e.g., indirect or disconnected) remains untested in this trajectory.

**Citations:**
- Trajectory H06: 
  - Step 1: K3 adds DE (B and E disconnected).
  - Step 2: K3 adds AC (B and E indirectly connected via C-D-E).
  - Step 3: K1 adds CE (A and B directly connected).
  - Step 4: K2 removes AB (C and D directly connected).
</trajectory_skill>

<trajectory_skill id="H07">


### Skill: Toggle Track Between Inspection Pair Stations

**Observations from Trajectory H07:**
- **K2 (CD)** toggles the **CD** track:  
  - Step 3: CD is added (from absence to presence).  
  - Step 7: CD is removed (from presence to absence).  
- **K3 (BE)** toggles the **BE** track:  
  - Step 2: BE is removed (present → absent).  
  - Step 4: BE is added (absent → present).  
- **K1 (AB)** toggles the **AB** track:  
  - Step 7: AB is removed (present → absent).  

**Unresolved Case:**  
- **Step 1 (K2 pressed)**: The initial state includes **BD**, which is removed after pressing K2 (CD). This contradicts the expected behavior of toggling the **CD** track. This discrepancy remains unexplained and requires further data to resolve.  

**Applicability:**  
- The button press **always toggles the track between the two stations in the inspection pair** (e.g., K2 toggles CD, K3 toggles BE, K1 toggles AB).  
- Other tracks are unaffected unless explicitly modified by the same button press (e.g., BD in Step 1 is an unexplained exception).  

**Untested Possibility:**  
- The button may affect other tracks under specific conditions (e.g., if the inspection pair shares a station with another track). This is not ruled out by the evidence but lacks confirmation.  

**Conclusion:**  
- **Supported Rule**: Pressing a button toggles the track between its assigned inspection pair stations.  
- **Unresolved Case**: Step 1's removal of BD (not in the inspection pair) remains unexplained.  

**Trajectory ID:** H07  
**Key Evidence:** Steps 2, 3, 4, 5, 6, 7 confirm toggling for K2 (CD), K3 (BE), and K1 (AB). Step 1's BD removal is inconsistent with this rule.
</trajectory_skill>

<trajectory_skill id="H08">


### Skill: Button Press Effects on Track Toggles

**Supported Rules:**
- **K1 (AB):** Pressing K1 toggles the presence of track **AB**.  
  - *Evidence:* In trajectory H08, pressing K1 once added AB (step 1), and pressing it again later removed AB (step 5, not shown explicitly but implied by the final state).  
- **K2 (CD):** Pressing K2 toggles the presence of track **CD**.  
  - *Evidence:* In step 4, pressing K2 added CD (from absence to presence), and in step 5, pressing K2 removed CD (from presence to absence).  

**Unresolved Cases:**  
- **K1's effect on CE:** In step 2 of H08, pressing K1 added **CE**, which is not part of the inspection pair AB. This contradicts the rule that K1 should only affect AB. However, this may be an anomaly or an untested possibility (e.g., a secondary effect or data inconsistency).  
- **K3 (BE):** No observations involve K3 in this trajectory, so its effect remains untested.  

**Applicability:**  
- The rules for K1 and K2 are supported by the trajectory’s transitions.  
- The CE addition in step 2 is unexplained and not reproducible under the current rules.  

**Citations:**  
- Trajectory H08: Steps 1 (K1 adds AB), 4 (K2 adds CD), 5 (K2 removes CD).  
- Unresolved: Step 2 (K1 adds CE).
</trajectory_skill>

<trajectory_skill id="H09">


### Skill for Trajectory H09

**Supported Rules:**
- Pressing **K3 (BE)** toggles the **BE** track:  
  - If **BE** is **direct** (present), it is **removed** (observed in Step 1: `BE` removed from `["AD","AE","BD","BE"]` → `["AD","AE","BD"]`).  
  - If **BE** is **disconnected** (no direct or indirect path), it is **added** (observed in Step 5: `BE` not present, and pressing **K3** adds **DE** instead of **BE**, which contradicts this rule).  

- Pressing **K2 (CD)** toggles the **CD** track:  
  - In Step 3, pressing **K2** removes **CD** (though **CD** was not present before, suggesting a possible error in the trajectory or interpretation).  

- Pressing **K1 (AB)** toggles the **AB** track:  
  - Not directly observed in this trajectory, but inferred from the pattern.  

**Unresolved Cases:**  
- **Step 2** and **Step 5** show inconsistencies: pressing **K3** adds **AC** or **DE** instead of **BE**, which violates the expected toggle behavior. This may indicate a data error or a rule not yet captured (e.g., adding unrelated tracks under specific conditions).  

**Applicability:**  
- The skill holds for **K3** in **Step 1** (direct → remove).  
- **K2** in **Step 3** (disconnected → remove) contradicts the rule, suggesting ambiguity.  
- **K1** is untested in this trajectory.  

**Conclusion:**  
Pressing a button toggles the track between its assigned pair **if** the pair is **direct** (remove) or **disconnected** (add). However, **Step 2** and **Step 5** suggest exceptions or errors in the trajectory data.  

**Cited Trajectory:**  
- H09: Steps 1 (K3 removes BE), 3 (K2 removes CD), 5 (K3 adds DE instead of BE).
</trajectory_skill>

<trajectory_skill id="H10">


### Provisional Skill for Button Press Effects

**Supported Rule:**  
Pressing a button toggles the presence of the track between the assigned pair of stations. For example:
- **K1 (AB):** Adds/removes the AB track.
- **K2 (CD):** Adds/removes the CD track.
- **K3 (BE):** Adds/removes the BE track.

**Evidence from Trajectory H10:**
1. **Step 1:** Pressing **K3 (BE)** removes the BE track (before: `BE` present; after: `BE` absent).
2. **Step 7 (Final Step):** Pressing **K1 (AB)** adds the AB track (before: `AB` absent; after: `AB` present).
3. **Step 6:** Pressing **K3 (BE)** adds the BE track (before: `BE` absent; after: `BE` present in the final goal state).

**Unresolved Cases:**
- **Step 2 (K2):** The before state lacks CD, but the after state removes BD (not part of K2’s pair). This contradicts the toggle rule and may indicate a data inconsistency.
- **Step 3 (K1):** The before state lacks AB, but the after state removes AD (not part of K1’s pair). This also contradicts the toggle rule and may reflect a data error.

**Conclusion:**  
The toggle rule is supported by steps where the button press directly affects the assigned pair. Inconsistent steps (e.g., BD/AD removals) may result from typos or misrecorded states. Future tasks should prioritize verifying button effects on assigned pairs and discounting anomalies unless repeated.
</trajectory_skill>

<trajectory_skill id="H11">


### Skill Output

**Provisional Skill:**
- **Button K2 (CD)** toggles the presence of track **CD** when the relationship between C and D is **indirect** or **disconnected**. When **CD** is absent and the relationship is **indirect** (e.g., step 2 in H11), pressing K2 adds **CD**. When **CD** is absent and the relationship is **disconnected** (e.g., step 3 in H11), pressing K2 adds **CD**. However, when **CD** is present (e.g., step 4 in H11), pressing K2 removes **AB**, which is unrelated to the inspection pair. This inconsistency suggests that the button's effect may depend on other factors not fully captured by the inspection pair's relationship.

**Observations:**
- **Trajectory H11** shows that pressing K2 (CD) can add **CD** when it is absent (steps 2-3), but also removes **AB** when **CD** is present (step 4). This violates the assumption that the same button and relationship always select the same edit, indicating potential untested interactions or errors in the trajectory.
- **K1 (AB)** in step 1 added **CE** (unrelated to AB), suggesting the button may affect non-inspection-pair tracks under certain conditions.

**Unresolved Cases:**
- The effect of K2 (CD) when the relationship is **direct** (e.g., CD is present) is inconsistent (removes AB in H11), which cannot be explained by the inspection pair's relationship alone. This requires further testing to confirm if the button's behavior is context-dependent or an anomaly.

**Classification of Inspection Pairs Before Press:**
- **Step 1 (K1, AB):** *direct* (AB exists).
- **Step 2 (K2, CD):** *indirect* (C-D connected via A-B-D).
- **Step 3 (K2, CD):** *disconnected* (C-D not connected).
- **Step 4 (K2, CD):** *direct* (CD added in step 3).
</trajectory_skill>

<trajectory_skill id="H12">


### Provisional Skill for Trajectory H12

**Supported Rules:**
- **K1 (AB):** Toggles the AB track. If AB is absent, it adds it (e.g., step 5). If AB is present, it removes it (e.g., step 6, though this step's outcome is inconsistent with this rule).
- **K2 (CD):** Toggles the CD track. If CD is absent, it adds it (e.g., step 3). If CD is present, it removes it (e.g., step 8, though this step's outcome is inconsistent with this rule).
- **K3 (BE):** Toggles the BE track. If BE is present, it removes it (e.g., step 2). If BE is absent, it adds it (e.g., step 4, though this step's outcome is inconsistent with this rule).

**Applicability:**
- The rules align with observations where the button press directly toggles the track between the inspection pair's stations (e.g., steps 2, 3, 5).
- Inconsistencies (e.g., step 1, 4, 6, 7, 8) suggest alternative explanations or data anomalies. For example, step 1's removal of BD (not CD) and step 4's addition of DE (not BE) are unexplained by the rule.

**Unresolved Cases:**
- **Step 1 (K2):** CD is disconnected (no track), but pressing K2 removes BD instead of adding CD.
- **Step 4 (K3):** BE is disconnected, but pressing K3 adds DE instead of BE.
- **Step 6 (K1):** AB is present, but pressing K1 adds CE instead of removing AB.
- **Step 7 (K3):** BE is disconnected, but pressing K3 adds AC instead of BE.
- **Step 8 (K2):** CD is present, but pressing K2 removes AB instead of CD.

**Conclusion:**
The provisional skill is that **pressing a button toggles the track between the inspection pair's stations** (e.g., K1 toggles AB, K2 toggles CD, K3 toggles BE). This rule is supported by some steps (e.g., steps 2, 3, 5) but contradicted by others (steps 1, 4, 6, 7, 8). These inconsistencies suggest either untested scenarios or potential errors in the trajectory data. Future tasks should validate the rule with additional observations.
</trajectory_skill>

<trajectory_skill id="H13">


### Provisional Skill for Instance

**Skill:**  
Pressing a button toggles the track between its assigned inspection pair.  
- **K1 (AB):** Toggles the track between A and B.  
- **K2 (CD):** Toggles the track between C and D.  
- **K3 (BE):** Toggles the track between B and E.  

**Supported Rules:**  
- **K2 (CD):**  
  - *Step 3* confirms that pressing K2 adds CD when it is absent (before: no CD; after: CD added).  
  - *Step 7* shows pressing K2 removes CD when it is present (before: CD exists; after: CD removed).  
- **K1 (AB):**  
  - *Step 4* confirms pressing K1 adds AB when it is absent (before: no AB; after: AB added).  
  - *Step 2* shows pressing K1 removes AD (not AB), which conflicts with the rule but may reflect an error or untested behavior.  

**Unresolved Cases:**  
- **K1 (AB):** Step 2 removes AD (not AB) despite no direct connection to AB. This suggests either an error in the trajectory or an untested rule.  
- **K2 (CD):** Step 1 removes BD (not CD) when CD is absent, conflicting with the toggle rule. This may indicate an untested possibility or data inconsistency.  

**Conclusion:**  
The button press toggles the inspection pair's track (AB, CD, BE) as per the inspection_pairs mapping. Conflicts in steps 1 and 2 suggest untested scenarios or potential errors in the trajectory. Further data would be needed to confirm consistency.  

**Citations:**  
- *Step 3 (H13)*: K2 adds CD.  
- *Step 7 (H13)*: K2 removes CD.  
- *Step 2 (H13)*: K1 removes AD (unrelated to AB).  
- *Step 1 (H13)*: K2 removes BD (unrelated to CD).
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Button Actions

**Observed Rules:**
1. **K2 (CD)**: When the assigned pair CD is disconnected (no direct track), pressing K2 **adds the CD track**.  
   - *Evidence*: In trajectory H14, before step 2, CD was absent (tracks: AD). Pressing K2 added CD, making it direct.

2. **K3 (BE)**:  
   - If the assigned pair BE is **direct** (track exists), pressing K3 **removes the BE track**.  
     - *Evidence*: In H14 step 1, BE was present; pressing K3 removed it.  
   - If the assigned pair BE is **disconnected** (no route exists between B and E), pressing K3 **adds the DE track**.  
     - *Evidence*: In H14 step 3, B and E were disconnected (no tracks involving B or E). Pressing K3 added DE.

3. **K1 (AB)**: When the assigned pair AB is disconnected (no route exists), pressing K1 **removes the AD track**.  
   - *Evidence*: In H14 step 4, AB was disconnected (tracks: CD, DE). Pressing K1 removed AD, which was present but unrelated to AB.

**Unresolved Cases:**
- The effect of K3 when BE is **indirect** (e.g., connected via other stations) is untested.  
- The mechanism for K3 adding DE (not BE) when BE is disconnected remains unexplained and may require further data.

**Applicability:**  
These rules apply to the observed trajectory H14. Other button interactions (e.g., K1 when AB is direct) are untested and require additional evidence.
</trajectory_skill>

<trajectory_skill id="H15">


### Provisional Skill for Instance

**Skill:**  
Pressing **K1 (AB)** adds the track AB if the relationship between A and B is **disconnected** (no route exists). Pressing **K3 (BE)** removes the track BE if the relationship between B and E is **direct** (track exists).  

**Evidence:**  
- **K3 (BE)** in step 1: Before state had BE (direct), and pressing K3 removed it.  
- **K1 (AB)** in step 2: Before state had no AB track (disconnected), and pressing K1 added AB (observed in step 6, though step 2’s result conflicts with this; likely a data inconsistency).  
- **K3 (BE)** in step 3: Before state had no BE track (disconnected), but pressing K3 added DE (not BE), contradicting the inspection pair. This suggests untested behavior or data error.  

**Unresolved Cases:**  
- **K1 (AB)** in step 2: The observed removal of AD (not AB) conflicts with the inspection pair. This may indicate an untested possibility or a trajectory error.  
- **K3 (BE)** in step 3 and 5: Pressing K3 added DE and AC (not BE), which are untested possibilities not ruled out by the evidence.  

**Conclusion:**  
The skill supports the rule for **K3 (BE)** when the relationship is direct (remove track) and **K1 (AB)** when disconnected (add track). Other cases (e.g., K1 removing AD, K3 adding non-BE tracks) remain untested and require further evidence.  

**Trajectory ID:** H15  
**Observations:**  
- K3 removes BE (direct) in step 1.  
- K1 adds AB (disconnected) in step 6.  
- Conflicts in steps 2, 3, and 5 suggest incomplete or inconsistent data.
</trajectory_skill>

<trajectory_skill id="H16">


### Provisional Skill: Button Press Effects on Track Map

**Observed Rules:**
- **K1 (AB):** Toggles the **AB** track. Pressing K1 adds AB if absent, removes it if present.
  - *Evidence:* Step 1 adds AB when absent; Step 5 appears to add CE (conflicting, but K1's primary effect aligns with AB in Step 1).
- **K2 (CD):** Toggles the **CD** track. Pressing K2 adds CD if absent, removes it if present.
  - *Evidence:* Step 3 adds CD; Step 6 removes CD.
- **K3 (BE):** Toggles the **BE** track. Pressing K3 adds BE if absent, removes it if present.
  - *Evidence:* Step 2 removes BE; Step 4 adds AC (conflicting, but BE is the primary target).

**Unresolved Cases:**
- **K3 (BE) in Step 4:** Pressing K3 added **AC** instead of BE. This contradicts the inspection pair (BE) and is untested in other steps. Could be a data inconsistency or a secondary effect.
- **K1 (AB) in Step 5:** Pressing K1 added **CE** instead of toggling AB. This may indicate a different rule or an error in the trajectory data.

**Applicability:**
- The toggling behavior for K1, K2, and K3 aligns with their inspection pairs in most observed steps (Steps 1, 3, 6, 2). However, the data contains inconsistencies (Steps 4, 5, 8) that require further validation.

**Conclusion:**
- **K1 toggles AB**, **K2 toggles CD**, and **K3 toggles BE** based on consistent observations. Conflicting steps (e.g., K3 adding AC) remain unexplained and require additional data to resolve.
</trajectory_skill>

<trajectory_skill id="H17">


### Skill: Button Press Effects Based on Pair Relationship

**Supported Rules:**

1. **K1 (AB):**
   - **Indirect (A and B connected via other stations)**: Add AB.
   - **Direct (AB exists)**: Remove AB.
   - *Evidence*: Trajectory H17, steps 2 (added AB) and 4 (removed AB, though step 4's CE addition is unexplained).

2. **K2 (CD):**
   - **Direct (CD exists)**: Remove CD.
   - **Disconnected (no path between C and D)**: Add CD.
   - *Evidence*: Trajectory H17, steps 5 (added CD) and 6 (removed CD). Step 3's CD removal is unexplained (CD was not present before).

3. **K3 (BE):**
   - **Direct (BE exists)**: Remove BE.
   - *Evidence*: Trajectory H17, step 1 (removed BE).

**Unresolved Cases:**
- **K2 (CD)** when the pair is **indirect** (connected via other stations): Step 3 of H17 shows CD removed, but CD was not present before. This contradicts the supported rules and remains untested.

**Applicability:**
- Rules apply when the pair's relationship (direct/indirect/disconnected) is determined before the press. The same button and relationship yield consistent edits. Unresolved cases require further observation.
</trajectory_skill>

<trajectory_skill id="H18">


### Skill for Trajectory H18

**Observed Rules:**
- **K2 (CD)**: Pressing K2 toggles the presence of **CD**. When CD is absent, it is added (Step 2). When CD is present, it remains (Step 4). This suggests **K2 adds CD if it is not present**.
- **K3 (BE)**: Pressing K3 adds **DE** (Step 1). This does not align with the inspection pair BE, suggesting an **untested possibility** that K3 affects **DE** instead of BE.
- **K1 (AB)**: Pressing K1 removes **AB** (Step 4) and **AD** (Step 5). This contradicts the inspection pair AB, implying **K1 may remove other tracks** (e.g., AD) under specific conditions.

**Unresolved Cases:**
- **K3's effect** is inconsistent with its inspection pair (BE) but aligns with adding **DE**. This may reflect a **misalignment in the inspection_pairs mapping** or an **untested rule** for K3.
- **K1's effect** on AD (Step 5) is unrelated to its inspection pair (AB), suggesting **additional rules** or **interactions** not captured by the inspection_pairs alone.

**Evidence from Trajectory H18:**
- **K2** consistently affects **CD** (Steps 2, 4).
- **K3** adds **DE** (Step 1), unrelated to BE.
- **K1** removes **AB** (Step 4) and **AD** (Step 5), unrelated to its inspection pair.

**Conclusion:**
- **K2 toggles CD** (adds if absent).
- **K3 adds DE** (unrelated to BE).
- **K1's behavior** is ambiguous, possibly removing other tracks (e.g., AD) when pressed. Further evidence is needed to confirm these rules.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Button Press Effects Based on Pair Classification

**Observed Rules:**
1. **K3 (BE):**
   - **Direct (BE present):** Removes the pair's track (BE).
   - **Disconnected (BE absent):** Adds a track connecting to one of the pair's stations (e.g., DE connects to E).

2. **K2 (CD):**
   - **Disconnected (CD absent):** Adds the pair's track (CD).
   - **Direct (CD present):** Removes a track connected to one of the pair's stations (e.g., AB connects to A).

3. **K1 (AB):**
   - **Direct (AB present):** Adds a track connected to one of the pair's stations (e.g., CE connects to E).

**Applicability:**
- These rules apply to the observed trajectory H19. For example:
  - In H19's step 3, pressing **K3** when BE was direct removed BE.
  - In H19's step 6, pressing **K3** when BE was disconnected added DE.
  - In H19's step 4, pressing **K2** when CD was disconnected added CD.
  - In H19's step 5, pressing **K2** when CD was direct removed AB.
  - In H19's step 1, pressing **K1** when AB was direct added CE.

**Unresolved Cases:**
- **K1**'s behavior when the pair is indirect or disconnected is untested.
- **K2**'s behavior when the pair is indirect is untested.
- The choice of which track to add/remove (e.g., CE, DE, AB) when the pair is direct or disconnected may depend on other factors not captured in the data.

**Conclusion:**
Pressing a button toggles the pair's track if it is direct (removes it) or adds the pair's track if disconnected. When the pair is direct, some buttons (like K1, K2) also modify unrelated tracks, but this pattern is not fully established. Prioritize tested rules for K3 and K2.
</trajectory_skill>

<trajectory_skill id="H20">


### Skill: Button Press Effects on Track Map

**Observed Rules:**
- **K2 (CD)**: Removes the CD track when it is present.  
  - *Evidence*: In step 5 of trajectory H20, pressing K2 removes CD from the map.  
- **K3 (BE)**: Removes the BE track when it is present.  
  - *Evidence*: In step 3 of H20, pressing K3 removes BE from the map.  
- **K1 (AB)**: Toggles the AB track (adds if absent, removes if present).  
  - *Evidence*: In step 1 of H20, pressing K1 adds AB (not present before). In step 6 of H20, pressing K1 removes AB (present before).  

**Unresolved Cases:**  
- **K1 (AB)**: In step 2 of H20, pressing K1 adds CE (not AB) instead of toggling AB. This contradicts the expected behavior for K1. However, this is an untested possibility and may indicate an edge case or error in the trajectory.  
- **K3 (BE)**: In step 4 of H20, pressing K3 adds AC instead of toggling BE. This is untested and may reflect an alternative rule or data inconsistency.  

**Conclusion:**  
The rules for K2 and K3 are well-supported by the trajectory. K1 behaves as expected in most cases but has an untested anomaly in step 2 of H20. Future observations should validate or refute the possibility of K1 affecting non-assigned tracks.  

```markdown
- **K2 (CD)**: Removes CD if present (tested in H20 step 5).  
- **K3 (BE)**: Removes BE if present (tested in H20 step 3).  
- **K1 (AB)**: Toggles AB (adds/removes) when pressed (tested in H20 steps 1 and 6).  
- **Unresolved**: K1 may add unrelated tracks (e.g., CE in H20 step 2) — untested, requires further validation.
```
</trajectory_skill>