---
name: dependency-w06-r11
description: |
  Provisional Skill: Core Formation Prerequisites
---

### Provisional Skill: Core Formation Prerequisites

**Established Rules:**  
- The `form_core` operation requires the `treat_core` output as a prerequisite.  
- The trajectory shows that attempting `form_core` without completing `treat_core` results in a `missing_processing_prerequisite` error, scrapping the workpiece.  

**Applicability:**  
- To produce `output:form_core`, `output:treat_core` must be completed first.  
- The observed failure in step 4 confirms that `treat_core` was not executed prior to `form_core`, violating the implicit dependency.  

**Unresolved Cases:**  
- The exact dependency graph for core-related operations (e.g., whether `form_core` also requires `calibrate_bench` or `shape_joint`) is not fully tested.  
- Alternative explanations (e.g., missing inputs from starting_stock) are preserved but ruled out by the `missing_processing_prerequisite` error, which directly points to incomplete prior processing.  

**Actionable Insight:**  
Always complete `treat_core` before `form_core` to avoid scrapping the workpiece. Reorder steps to ensure dependencies are met.
