---
name: dependency-w04-r05
description: |
  Provisional Skill: Product-Luma Assembly Sequence
---

### Provisional Skill: Product-Luma Assembly Sequence

**Supported Rules:**
- **Core Processing Dependency:** The [reuse skill: core-processing | when: core preparation needed | provides: output:form_core, output:treat_core] sequence is required to prepare the core component for product-luma. Both outputs are prerequisites for downstream operations.
- **Joint Processing Dependency:** The `activate_joint` → `shape_joint` sequence is necessary to prepare the joint component. These outputs (`output:activate_joint`, `output:shape_joint`) are required for assembly.
- **Final Assembly:** The `assemble_unit` operation consumes all prior outputs (`output:form_core`, `output:treat_core`, `output:activate_joint`, `output:shape_joint`) to produce `output:assemble_unit`, which satisfies the product-luma target.
- **Submission:** The `finish_work_order` tool is used to submit the completed product-luma when all required outputs are available.

**Applicability:**
- This sequence is valid for this instance, as observed in the trajectory. The order of operations ensures all prerequisites are met before assembly, and the submission tool matches the target.

**Unresolved Cases:**
- **Alternative Orders:** The evidence does not rule out reordering independent operations (e.g., `calibrate_bench` or `tune_unit`), but these were not required in this case.
- **Untested Possibilities:** Whether `treat_core` and `form_core` could be merged or replaced by a single operation is untested here.
- **Resource Constraints:** The trajectory used 5 work units (one per step). If work units were limited, this sequence might not be feasible, but this case had sufficient resources.

**Observations:**
- The trajectory confirms that completing the [reuse skill: core-processing] sequence, `activate_joint`, `shape_joint`, and `assemble_unit` in sequence meets the product-luma acceptance criteria.
- Repeating any step (e.g., [reuse skill: core-processing] again) would scrap the workpiece, as per the rules.
