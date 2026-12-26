---
name: dependency-w10-r12
description: |
  Provisional Skill: **Activate Joint Before Shaping**
---

### Provisional Skill: **Activate Joint Before Shaping**

**Supported Rules & Observations:**
- To produce the **shaped joint output** (`output:shape_joint`), the **joint-activation station** (`activate_joint`) must be completed **before** attempting to run the joint-shaping station (`shape_joint`).  
- In the observed trajectory, the attempt to run `shape_joint` failed with a **missing processing prerequisite**, and the `activate_joint` output was not present in `available_outputs` at that step.  
- The starting stock included the **treated core** (`output:treat_core`), but this alone was insufficient for `shape_joint`.  

**Applicability:**  
- This rule applies when the target is `output:shape_joint` and the workpiece lacks `output:activate_joint`.  
- Independent operations (e.g., `form_core`, `assemble_unit`) can be performed in parallel but do not substitute for missing prerequisites.  

**Unresolved Cases & Alternatives:**  
- The evidence **rules out** proceeding to `shape_joint` without first completing `activate_joint` in this instance.  
- **Untested possibilities** include whether other outputs (e.g., `output:tune_unit`, `output:package_unit`) could indirectly satisfy `shape_joint`’s prerequisites, but no such dependencies are observed here.  
- A single example cannot confirm that `activate_joint` is **always** required for `shape_joint`; alternative workflows may exist in other contexts.  

**Preserved Constraints:**  
- Reusing existing outputs (e.g., `output:treat_core`) is valid but does not bypass required steps.  
- Repeating a failed operation (e.g., retrying `shape_joint`) would permanently scrap the workpiece.  

[reuse skill: core-formation-and-assembly-prerequisites | when: foundational core and assembly outputs required | provides: `output:form_core`, `output:assemble_unit`]
