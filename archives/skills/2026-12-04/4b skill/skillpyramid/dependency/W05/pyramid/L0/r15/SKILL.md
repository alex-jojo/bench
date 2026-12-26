---
name: dependency-w05-r15
description: |
  **Provisional Skill:**
---

**Provisional Skill:**  
The calibrated fixture output (`output:calibrate_bench`) requires prior completion of `treat_core` and `shape_joint`, but **fails if attempted without the core-treatment step**. This establishes that `treat_core` is a prerequisite for `calibrate_bench`, as the latter was voided during execution.  

**Observed Rules:**  
- `calibrate_bench` cannot be completed unless `treat_core` is already available.  
- The sequence `activate_joint → shape_joint → treat_core → calibrate_bench` is invalid, as `calibrate_bench` failed due to missing prerequisites.  

**Untested Possibility:**  
Could `calibrate_bench` succeed if executed **before** `treat_core`? The trajectory did not test this order, so it remains unresolved.  

**Evidence-Ruled-Out Case:**  
The failure of `calibrate_bench` confirms that **`treat_core` must precede it**, as the system discarded the candidate without this input. Alternative explanations (e.g., tool malfunctions) are preserved but unverified.  

**Key Insight:**  
The work order ended due to a prerequisite mismatch, not a tool failure, highlighting the critical dependency of `calibrate_bench` on `treat_core`.
