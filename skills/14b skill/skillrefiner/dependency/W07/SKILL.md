---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

**Core Rules:**
1. **Prerequisite Validation Mandatory**  
   Before any processing tool invocation, use `inspect` to verify all required inputs are present in `available_outputs`. This applies to all operations except `inspect` and `deliver`.

2. **Sequential Acceptance Rules**  
   Delivery requires:  
   `output:calibrate_bench` (dependent on `form_core`/`assemble_unit` completion)  
   `output:assemble_unit` (requires `form_core`, `shape_joint`, `treat_core` in `available_outputs`)  
   `output:package_unit` (requires `assemble_unit` completion)  
   All must be explicitly verified via `inspect` before `deliver` or `package_unit`.

3. **Minimal Processing Path**  
   If target outputs are missing from `starting_stock`, execute the minimal processing step directly producing the needed output (without assuming intermediate dependencies). For example:  
   - To produce `output:shape_joint`, first confirm `output:activate_joint` exists in `starting_stock` or is generated via `activate_joint` (if missing). If present, execute `shape_joint` directly without re-activating.

4. **Starting Stock Inspection First**  
   Before initiating any processing, inspect `starting_stock` to verify presence of required outputs. If absent, execute the minimal processing step that directly produces the needed output without assuming intermediate dependencies.