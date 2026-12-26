<trajectory_skill id="H01">


### Provisional Skill

**Rules Derived from Trajectory H01:**

1. **K1 (AB):**  
   - **If AB is direct (track AB exists):** Remove AB.  
   - **If AB is disconnected:**  
     - **If CD exists:** Remove CD.  
     - **If CD does not exist:** Add BE.  

2. **K2 (CD):**  
   - **If CD is direct (track CD exists):** Remove AD.  
   - **If CD is disconnected:** Add DE.  

3. **K3 (BE):**  
   - **If BE is disconnected:** Add AE.  
   - **If BE is direct (track BE exists):** Add AC.  

**Observations Supporting Rules:**  
- **K1** removes AB (step 3) when direct, removes CD (step 4) when AB is disconnected and CD exists, and adds BE (step 6) when AB is disconnected and CD is absent.  
- **K2** removes AD (step 1) when CD is direct, and adds DE (step 5) when CD is disconnected.  
- **K3** adds AE (step 2) when BE is disconnected, and adds AC (step 7) when BE is direct.  

**Unresolved Cases:**  
- The rule for **K1** when AB is disconnected and CD is absent (e.g., step 6) is supported, but no evidence confirms this is the only behavior.  
- No trajectory data tests **K3** when BE is indirect (e.g., connected via other stations).  

**Applicability:**  
These rules apply to the provided trajectory and are consistent with the observed edits. Other scenarios (e.g., K3 with BE indirect) remain untested.
</trajectory_skill>

<trajectory_skill id="H05">


### Skill: Button Action Rules Based on Inspection Pair Relationships

**Supported Rules:**
- **K1 (AB):** When the relationship between A and B is *direct* (track AB exists), pressing K1 **removes AB**.  
  *Evidence:* Trajectory H05, step 1: AB is removed after pressing K1 when the initial map had AB.  

- **K3 (BE):** When the relationship between B and E is *disconnected* (no direct or indirect path), pressing K3 **toggles a track connected to E** (e.g., removes CE if present, adds AE if absent).  
  *Evidence:*  
  - Step 2: CE is removed after pressing K3 when BE was disconnected.  
  - Step 4: AE is added after pressing K3 when BE remained disconnected.  

- **K2 (CD):** When the relationship between C and D is *direct* (track CD exists), pressing K2 **removes a track connected to D** (e.g., AD).  
  *Evidence:* Trajectory H05, step 3: AD is removed after pressing K2 when CD was present.  

**Unresolved Cases:**
- The rule for **K2** is untested beyond this trajectory. It is unclear whether removing AD is a general pattern or specific to the initial state.  
- **K3** toggles tracks connected to E, but it is not confirmed whether this applies to all tracks connected to E or only specific ones (e.g., CE/AE in this case).  

**Applicability:**  
- These rules apply to the observed trajectory but require further testing to confirm consistency across different states.  
- The same button may affect different tracks depending on the current map state, as seen with K3 (CE → AE).  

**Citations:**  
- Trajectory H05: Steps 1–4 show the effects of K1, K2, and K3 under varying relationships.  
- Terminal reward = 0: The goal (adding BE) was not achieved within the budget, suggesting the rules for K3 may not reliably add BE directly.
</trajectory_skill>

<trajectory_skill id="H14">


### Provisional Skill for Button Actions

**Supported Rules:**

- **K1 (AB):**  
  - If **A and B are directly connected** (direct), pressing K1 **removes AB** (Observed in H14 step 1).  
  - If **A and B are disconnected**, pressing K1 **adds BE** (Observed in H14 steps 6 and 8).  

- **K2 (CD):**  
  - If **C and D are disconnected**, pressing K2 **adds CD** (Observed in H14 steps 3 and 7).  
  - If **C and D are directly connected**, pressing K2 **removes a track connected to D** (e.g., AD in H14 step 4).  

- **K3 (BE):**  
  - If **B and E are disconnected**, pressing K3 **adds AE** (Observed in H14 step 2).  
  - If **B and E are indirectly connected**, pressing K3 **removes CD** (Observed in H14 step 5).  

**Unresolved Cases:**  
- K2’s behavior when **C and D are indirectly connected** is untested (no evidence in the trajectory).  
- K3’s behavior when **B and E are directly connected** is untested.  
- K1’s behavior when **A and B are indirectly connected** (e.g., step 8) adds BE, but it’s unclear if this is a general rule or an anomaly.  

**Key Observations:**  
- The edit target depends on the **inspection pair’s relationship** (direct/indirect/disconnected) and may involve **non-inspection-pair tracks** (e.g., K2 removing AD in step 4).  
- Trajectory H14 confirms K1 and K2 rules for direct/disconnected states, but K3’s behavior is less consistent.  

**Limitations:**  
- A single example (e.g., step 2 for K3) cannot confirm an always/never rule.  
- The rule for K2 when **C and D are indirectly connected** remains untested.
</trajectory_skill>

<trajectory_skill id="H19">


### Skill: Button Press Effects Based on Inspection Pair Relationships

**Observed Rules from Trajectory H19:**

1. **K2 (CD) Button:**
   - **If CD is direct (track exists):**  
     - *Effect:* Removes **AD** (a track connected to D but not part of the inspection pair).  
     - *Evidence:* Step 1: Initial tracks `["AC", "AD", "CD"]` → After pressing K2, `["AC", "CD"]` (AD removed).  
   - **If CD is disconnected (no track exists):**  
     - *Effect:* Adds **CD** (the inspection pair's track).  
     - *Evidence:* Step 5: Initial tracks `["AC", "AE", "DE"]` → After pressing K2, `["AC", "AE", "CD", "DE"]` (CD added).

2. **K1 (AB) Button:**
   - **If AB is disconnected (no route exists):**  
     - *Effect:* Removes **CD** (a track not directly related to AB).  
     - *Evidence:* Step 2: Initial tracks `["AC", "CD"]` → After pressing K1, `["AC"]` (CD removed).

3. **K3 (BE) Button:**
   - **If BE is disconnected (no route exists):**  
     - *Effect:* Adds **AE** (a track connecting E to A, indirectly aiding BE connectivity).  
     - *Evidence:* Step 4: Initial tracks `["AC", "DE"]` → After pressing K3, `["AC", "AE", "DE"]` (AE added).

**Unresolved Cases:**  
- The rules for K1 and K3 are based on a single observed instance each. Further data is needed to confirm if these effects are consistent across all states.  
- For K2, the choice of **AD** (instead of other tracks like AC or CD) when CD is direct remains unexplained and may depend on unstated criteria (e.g., track length, station degree).  

**Conclusion:**  
These rules are supported by the trajectory but are not universally confirmed. Future tasks should test whether K2's removal of AD is specific to this state or a general pattern.
</trajectory_skill>

<trajectory_skill id="H20">


### Provisional Skill: Button Effects and Relationships

**Observed Rules:**
1. **K2 (CD):**  
   - *If the relationship between C and D is **indirect** (connected via other stations), pressing K2 **adds** CD.*  
     - Example: Trajectory H20 Step 1 (before: CD absent, indirect connection via B).  
   - *If the relationship is **direct** (CD present), pressing K2 **removes** CD.*  
     - Example: Trajectory H20 Step 4 (before: CD present, direct track).  

2. **K3 (BE):**  
   - *If the relationship between B and E is **disconnected**, pressing K3 **adds** BE.*  
     - Example: Trajectory H20 Step 3 (before: BE absent, no connection between B and E).  

3. **K1 (AB):**  
   - *If the relationship between A and B is **direct** (AB present), pressing K1 **removes** AB.*  
     - Example: Trajectory H20 Step 2 (before: AB present).  
   - *If the relationship is **disconnected** (no connection between A and B), pressing K1 **adds** AB.*  
     - Example: Trajectory H20 Step 3 (before: AB absent, but this step involves K3).  
     - **Conflict noted:** Step 5 (before: AB absent, disconnected) shows K1 removing CD instead of adding AB. This contradicts the inferred rule and remains **untested** or **evidence of an exception**.

**Unresolved Case:**  
- Trajectory H20 Step 5: K1 (AB) pressed when A-B is disconnected. Expected: Add AB. Observed: CD removed. This contradicts the inferred rule for K1. **No evidence** supports this alternative behavior; it may be a data anomaly or require further testing.

**Conclusion:**  
- Rules for **K2** and **K3** are consistent with observed steps.  
- **K1**'s behavior is partially supported but has an unresolved contradiction in Step 5.  
- Future tasks should test K1's action when A-B is disconnected to confirm or refute the rule.
</trajectory_skill>