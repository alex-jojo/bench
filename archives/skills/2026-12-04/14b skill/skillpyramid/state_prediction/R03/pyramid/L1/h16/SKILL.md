---
name: state-prediction-r03-h16
description: |
  Provisional Skill for Instance with Reused Track Toggle Logic
---

### Provisional Skill for Instance

**Observations from Trajectory H16:**

- **K1 (AB):**  
  - **Step 1:** Removes BE (B-E).  
  - **Step 4:** Adds AC (A-C).  
  - **Inference:** Pressing K1 toggles tracks involving **A** or **B**. However, this is inconsistent with the direct assignment to AB. The removal of BE (B-E) and addition of AC (A-C) suggest indirect effects on tracks connected to A or B.  

- **K2 (CD):**  
  - **Step 3:** Removes BD (B-D).  
  - **Step 5:** Adds CD (C-D).  
  - **Step 6:** Adds AE (A-E).  
  - **Inference:** Pressing K2 toggles tracks involving **C** or **D**, but also indirectly affects A and B. The addition of CD aligns with the direct assignment, but the removal of BD and addition of AE suggest broader effects.  

- **K3 (BE):**  
  - **Step 2:** Removes BC (B-C).  
  - **Inference:** Pressing K3 toggles tracks involving **B** or **E**, but the removal of BC (B-C) aligns with indirect effects on B.  

**Supported Rules:**  
- Pressing a button affects tracks connected to **either station** in its assigned pair (e.g., K1: A or B, K2: C or D, K3: B or E).  
- This rule is supported by the observed changes in H16, where button presses toggled tracks involving one or both stations in the pair.  

**Unresolved Cases:**  
- The direct assignment of buttons to pairs (e.g., K1: AB) does not always correspond to toggling the AB track itself. For example, K1 toggled BE (B-E) in Step 1 and AC (A-C) in Step 4, which are not AB.  
- No evidence yet confirms whether this pattern holds universally (e.g., whether K2 always toggles C/D-connected tracks or if other patterns exist).  

**Conclusion:**  
Pressing a button toggles tracks connected to **either station** in its assigned pair (e.g., K1 affects A/B-connected tracks). This behavior is now delegated to the [reuse skill: button-toggle-state-dependent-track | when: button press and inspection pair | provides: track toggle based on station relationship].

**Citations:**  
- H16: K1 removed BE (B-E), added AC (A-C).  
- H16: K2 removed BD (B-D), added CD (C-D), added AE (A-E).  
- H16: K3 removed BC (B-C).
