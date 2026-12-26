# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.



### Initial Checks
Verify starting stock contents before processing. Confirm availability of required outputs in initial task description to avoid redundant steps.

### Prerequisite Verification
Use `inspect` to validate `available_outputs` and resource status before any processing. Execute tools in dependency order: assemble_unit → calibrate_bench → tune_unit → package_unit → deliver. Complete all intermediate steps before final processing.

### Tool Order
Follow acceptance rule order: assemble_unit → shape_joint → treat_core → activate_joint → form_core → calibrate_bench → tune_unit → package_unit. Reuse intermediate outputs (e.g., treated core, formed core) to minimize steps.

### Submission Requirements
Verify all acceptance rule outputs before submission. Use `finish_work_order` when target is met. Avoid reprocessing existing outputs to prevent workpiece scrapping.

### Minimal Tool Calls
Only perform operations explicitly required by acceptance rules. Focus on minimal steps to meet targets, avoiding redundant work units and failure risks.

### Validation Checkpoints
Inspect after: form_core, assemble_unit, package_unit. Submit only when inspection confirms all required outputs are present.

Check available starting stock for pre-processed outputs (activate_joint, form_core, treat_core). Directly execute required tools when prerequisites are met (e.g., `calibrate_bench` when activate_joint, form_core, and treat_core are present). Reuse available outputs to minimize redundant processing.

> See [processing-sequence.md](references/processing-sequence.md) for detailed workflow patterns.


## File references/processing-sequence.md

---
name: processing-sequence
description: Detailed workflow patterns for dependency management
---

# Processing Sequence Patterns

## Core Workflow
1. Always complete `form_core` before `assemble_unit`
2. Verify `form_core` is available via `inspect` before proceeding
3. Check acceptance rules for required outputs

## Inspection Checklist
- [ ] Run `inspect` after each operation
- [ ] Confirm all required outputs are present
- [ ] Validate output names match acceptance rules

## Failure Prevention
- Never call `assemble_unit` without `form_core`
- Always check prerequisite outputs before tool calls
- Use `inspect` to track available_outputs and remaining resources

