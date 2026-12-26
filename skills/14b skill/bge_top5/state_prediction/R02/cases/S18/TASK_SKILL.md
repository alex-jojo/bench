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