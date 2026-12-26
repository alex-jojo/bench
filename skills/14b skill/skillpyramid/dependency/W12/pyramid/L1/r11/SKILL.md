---
name: dependency-w12-r11
description: |
  Provisional Skill: Forming the Core Requires Pre-Treatment
---

### Provisional Skill: Forming the Core Requires Pre-Treatment

**Supported Rule:**  
To successfully produce the `output:form_core`, the [reuse skill: core-treatment-activation-validation | when: core treatment/joint activation required | provides: validated prerequisites] must be completed first. This ensures `output:treat_core` is available as a prerequisite for `form_core`. The trajectory confirms that omitting this step results in permanent workpiece failure (`candidate_void`).

**Applicability:**  
This rule applies when the target is `output:form_core` and the starting stock does not include `output:treat_core`. The failure mode directly implicates missing prerequisite validation through the shared atomic operation.

**Unresolved Cases:**  
- The exact input dependencies of `form_core` are not explicitly documented. While `treat_core` is confirmed as a prerequisite here, alternative dependencies (e.g., `shape_joint` or `calibrate_bench`) cannot be ruled out without further evidence.  
- The trajectory does not test whether `form_core` could succeed if the [reuse skill: core-treatment-activation-validation | when: core treatment/joint activation required | provides: validated prerequisites] were completed before it.  

**Alternative Explanations Preserved:**  
- The failure might stem from missing resources (e.g., insufficient work units) or an incorrect sequence of operations unrelated to `treat_core`. However, the observed error message (`missing_processing_prerequisite`) directly implicates a missing input, making the shared atomic operation the most likely candidate.  

**Actionable Insight:**  
For future tasks targeting `output:form_core`, prioritize completing the [reuse skill: core-treatment-activation-validation | when: core treatment/joint activation required | provides: validated prerequisites] before attempting `form_core`. Reuse existing outputs (e.g., `output:activate_joint` from starting stock) to minimize redundant processing.
