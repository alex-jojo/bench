---
name: dependency-w06-r02
description: |
  Form Core When Treated Core is Preexisting (reusing direct tool execution)
---

### Provisional Skill: Form Core When Treated Core is Preexisting  
**Supported Rules:**  
- If the target is `output:form_core` and `output:treat_core` is already in starting_stock, then `form_core` is the sole required processing step.  
- Submission via `finish_work_order` is valid once `output:form_core` is produced, as the target is met.  
- Inspection confirms availability of prerequisites and outputs, ensuring no redundant steps.  

**Observations Establish:**  
- The trajectory demonstrates that `form_core` was necessary to fulfill the work order’s target, as the starting_stock included only `output:treat_core`.  
- The use of `finish_work_order` after producing `output:form_core` aligns with the submission tool specified in the work order.  

**Unresolved Cases:**  
- If the target required additional outputs (e.g., `output:assemble_unit` or `output:package_unit`), this example does not address those dependencies.  
- The role of `inspect` in verifying intermediate states is critical, but its exact interaction with submission rules remains untested in this context.  

**Evidence Rules Out:**  
- Repeated use of `form_core` after success is invalid (processing is single-use).  
- Submitting via `deliver` instead of `finish_work_order` would fail, as the latter is explicitly designated for the target.  

**Alternative Explanations:**  
- The trajectory might have succeeded even without the second `inspect`, but the observation confirms completeness of required outputs.  
- The `treat_core` prerequisite could theoretically be missing, but the starting_stock explicitly states it is present.

**Workflow**  
1. [reuse skill: direct-tool-execution | when: treat_core in starting_stock | provides: direct output production]  
2. Confirm output availability via `inspect` or terminal success  
3. Submit via `finish_work_order` once `output:form_core` is produced  

**Constraints / Guardrails**  
- Only valid when prerequisites are explicitly met in starting_stock  
- Single-use: Repeating the tool after success scraps the workpiece  
- Cannot be applied to tools requiring intermediate steps (e.g., `assemble_unit`)
