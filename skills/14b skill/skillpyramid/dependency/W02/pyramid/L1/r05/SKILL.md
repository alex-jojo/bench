---
name: dependency-w02-r05
description: |
  Provisional Skill: Product-Luma Assembly Sequence with Prerequisite Validation
---

### Provisional Skill: Product-Luma Assembly Sequence with Prerequisite Validation

**Established Rules from Observations:**
- The successful production of a qualified `product-luma` requires the sequential execution of:  
  `form_core` → `activate_joint` → `shape_joint` → `calibrate_bench` → `assemble_unit` → `finish_work_order`.  
- The `treat_core` output was already present in the starting stock, but `form_core` was explicitly executed, suggesting it is a required prerequisite for downstream operations (even with `treat_core` pre-existing).  
- `assemble_unit` depends on all prior outputs (`form_core`, `activate_joint`, `shape_joint`, `calibrate_bench`) being completed.  
- `finish_work_order` confirms acceptance only after all required outputs are generated and assembled.

**Untested Possibilities vs. Ruled-Out Cases:**
- **Untested:** Alternative sequences (e.g., reordering `calibrate_bench` or `shape_joint`) or substituting `assemble_unit` with `package_unit`/`tune_unit` are not ruled out by this trajectory.  
- **Ruled Out:** Repeating a completed operation (e.g., re-running `form_core` after step 1) would permanently scrap the workpiece, as observed in the instruction set. This case did not test parallel execution of independent operations (e.g., `treat_core` and `form_core`).

**Reservations:**
- The necessity of `form_core` despite pre-existing `treat_core` may indicate a dependency not fully captured by the starting stock description.  
- No evidence confirms whether `calibrate_bench` is strictly required for `assemble_unit` or if it could be omitted in other scenarios.  

**Actionable Insight:**  
For future tasks, prioritize the observed sequence if `product-luma` is the target, but retain flexibility to test alternative paths where dependencies are ambiguous. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]

## Workflow
1. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
2. Execute `form_core` to produce `output:form_core`
3. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
4. Execute `activate_joint` to produce `output:activate_joint`
5. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
6. Execute `shape_joint` to produce `output:shape_joint`
7. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
8. Execute `calibrate_bench` to produce `output:calibrate_bench`
9. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
10. Execute `assemble_unit` to produce `output:assemble_unit`
11. [reuse skill: validate-prerequisites | when: tool execution | provides: prerequisite validation]
12. Execute `finish_work_order` to submit the product
