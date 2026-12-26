---
name: dependency-w04-r08
description: |
  Provisional Skill: **Product Delivery Sequence**
---

### Provisional Skill: **Product Delivery Sequence**

**Supported Rules**  
- To deliver a qualified product, the work order must complete the sequence:  
  `activate_joint → shape_joint → assemble_unit → tune_unit → package_unit`  
  (observed in this trajectory as necessary steps before delivery).  
- The `deliver` tool requires all outputs in the acceptance rule, which includes:  
  `output:activate_joint`, `output:shape_joint`, `output:assemble_unit`, `output:tune_unit`, and `output:package_unit`.  
- Starting stock already provided `output:calibrate_bench`, `output:form_core`, and `output:treat_core`, but these were not required for delivery in this case.  

**Applicability**  
- This sequence applies when the target is "Produce and deliver one qualified product" with the `deliver` submission tool.  
- Independent operations (e.g., `calibrate_bench`, `form_core`, `treat_core`) may be reordered or omitted if not required by the acceptance rule.  

**Unresolved Cases**  
- **Untested Possibility**: Could `assemble_unit` be deferred until after `tune_unit`? (This trajectory assumes a fixed order, but the rules allow reordering of independent operations.)  
- **Evidence-Ruled-Out**: Missing any of the five steps (`activate_joint`, `shape_joint`, `assemble_unit`, `tune_unit`, `package_unit`) would prevent delivery, as observed here (e.g., `deliver` failed in earlier steps if prerequisites were incomplete).  

**Observations**  
- The trajectory confirms that completing all five steps with `deliver` as the final action meets the target.  
- No alternative paths were tested in this instance.  

**Preserved Alternatives**  
- Other sequences (e.g., `shape_joint` before `activate_joint`) may work if dependencies permit, but this case does not test them.
