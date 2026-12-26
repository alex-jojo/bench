# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Verify starting_stock matches declared outputs. Confirm direct tool usage (e.g., calibrate_bench → output:calibrate_bench) and validate output availability in sequence using `inspect` after each operation. Follow strict processing order: treat_core → form_core; shape_joint → activate_joint → calibrate_bench → assemble_unit. Complete all seven outputs (treat_core, form_core, shape_joint, activate_joint, calibrate_bench, assemble_unit, tune_unit) before submission. Use `finish_work_order` for product acceptance only when all required outputs are present. Never skip steps, reorder operations, or add unnecessary processing. Always check acceptance rules match tool outputs before proceeding.


## Direct Output Production

Check if target outputs are available directly from starting_stock or prior processing. Example: `treat_core` in R01 required no intermediate steps.

[reference:workflow-patterns.md](references/workflow-patterns.md) for direct output patterns and [reference:pre_existing_outputs.md](references/pre_existing_outputs.md) for pre-existing output strategies.

## Resource Efficiency
Prioritize tools with lowest work unit cost. Always verify remaining resources before processing. Example: `treat_core` used 1 work unit (24 → 23).

## Pre-existing Output Handling
Use starting_stock outputs directly as inputs. Skip redundant processing if outputs match acceptance rules. Example: `output:activate_joint` in R04 eliminated unnecessary steps.

## Immediate Submission
Submit as soon as required outputs are available. Use `finish_work_order` for local targets or `deliver` for product orders. Example: R03 used direct submission after generating `output:shape_joint`.

## File references/pre_existing_outputs.md

## Handling Pre-Existing Outputs

When inspecting starting_stock, verify if required outputs (e.g., `treat_core`, `output:activate_joint`) are present. These outputs can be used directly as inputs for subsequent processing steps, eliminating redundant operations. Example: R04 used `output:activate_joint` directly for `shape_joint`.

## File references/workflow-patterns.md

## Workflow Patterns
### Direct Output Production
- Use tools like `treat_core` when target outputs are available directly
- No intermediate steps needed (as seen in R01)

### Resource Optimization
- Prioritize tools with minimal work unit consumption
- Example: `treat_core` used 1 work unit (24 → 23)

### Immediate Submission
- Submit after producing required outputs
- Use `finish_work_order` for local targets

