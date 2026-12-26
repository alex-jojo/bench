---
name: state-prediction-r01-h17
description: |
  Provisional Skill for Button Press Effects with Reuse
---

### Provisional Skill for Button Press Effects with Reuse

**Supported Rules:**

- **K1 (AB):**  
  - *Direct (AB exists):* [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove AB]  
  - *Indirect (A-B connected via E):* [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]  
  - *Disconnected (no path):* [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add AB]  

- **K2 (CD):**  
  - *Direct (CD exists):* [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove CD]  
  - *Indirect (C-D connected via B):* [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]  
  - *Disconnected (no path):* [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add CD]  

- **K3 (BE):**  
  - *Direct (BE exists):* [reuse skill: track-toggle-based-on-relationship | when: direct relationship | provides: remove BE]  
  - *Indirect (B-E connected via D):* [reuse skill: indirect-path-modification | when: indirect relationship | provides: modify indirect path]  
  - *Disconnected (no path):* [reuse skill: track-toggle-based-on-relationship | when: disconnected relationship | provides: add BE]  

**Applicability:**  
These rules apply to the observed trajectory **H17**. For example:  
- In **step 1**, K3 (BE) with an indirect relationship (B-D-E) delegates to **indirect-path-modification**.  
- In **step 5**, K3 (BE) with a disconnected relationship uses **track-toggle-based-on-relationship** to add **BE**.  
- In **step 3**, K2 (CD) with a direct relationship uses **track-toggle-based-on-relationship** to remove **CD**.  

**Unresolved Cases:**  
- The addition of **AE** in **step 4** (K1, disconnected A-B) does not directly connect A and B, suggesting the rule may not always prioritize direct connectivity.  
- The addition of **AD** in **step 8** (K2, indirect C-D) is untested for other scenarios (e.g., whether it affects other relationships).  

**Caveats:**  
- Rules are specific to the observed trajectory and may not generalize without further evidence.  
- The same action can have different effects in different states (e.g., K1 removes **AB** when direct but adds **AB** when disconnected).  

**Evidence Sources:**  
- Trajectory **H17** (steps 1–8) confirms these edits under specific pre-press relationships.  
- Failed episodes (e.g., step 4’s AE addition) show that edits may not always align with immediate connectivity goals.
