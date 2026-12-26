---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Key Rules:**
1. **Prerequisite Validation Mandatory:** Before any processing operation, inspect to verify all required inputs are present in available_outputs (per tool requirements). This prevents 'missing_processing_prerequisite' errors.
2. **Direct Path Priority:** If starting_stock contains required prerequisites, execute the target tool directly (e.g., activate_joint → output:activate_joint) without intermediate steps unless explicitly required by acceptance rules.
3. **Critical Sequencing:**
   - `assemble_unit` **requires** `output:shape_joint` (must be completed or in starting_stock).
   - `tune_unit` **requires** `output:package_unit` (must be completed or in starting_stock).
   - `package_unit` is a **mandatory prerequisite** for `deliver` or `finish_work_order` actions.
4. **Core Workflow Sequence:** If not in starting_stock, complete `form_core` → `treat_core` before `shape_joint`. Complete `calibrate_bench` before `assemble_unit`. Sequence `tune_unit` immediately before `package_unit`.
5. **Treat_Core Utility:** If `output:treat_core` is present in starting_stock or available_outputs, it can be used as a standalone target or as a prerequisite for `form_core` and `calibrate_bench` without intermediate processing.