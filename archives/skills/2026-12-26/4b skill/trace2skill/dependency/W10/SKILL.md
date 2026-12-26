---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Prerequisite Verification
Always inspect available_outputs before executing any tool to confirm all required inputs are present. For example, form_core requires output:calibrate_bench.

### Tool Dependency Order
Follow the exact sequence: form_core → treat_core → assemble_unit → activate_joint → calibrate_bench. Submit only when all required outputs (form_core, treat_core, assemble_unit, activate_joint, calibrate_bench) are validated in available_outputs.

### Inspection Protocol
Use the inspect tool at each decision point to verify:
1. Available outputs
2. Completed operations
3. Missing prerequisites

### Validation Checks
- Always use `inspect` to verify required outputs before executing any tool
- Confirm all inputs are available using `available_outputs` before processing
- When in doubt, reference the acceptance rules for the target product to identify required outputs

### Tool Usage Rules
- Use `inspect` as a pre-check for all tool calls
- Never execute `shape_joint` without `assemble_unit` output
- Complete `assemble_unit` before `shape_joint`
- Follow dependency chains strictly (e.g., `form_core` → `treat_core` → `assemble_unit`)

### Workflow Steps
1. Verify target output requirements from the work order
2. Execute required processing operations in sequence
3. Inspect after each processing step to confirm output availability
4. Submit when all required outputs are confirmed

### Key Principles
- Always inspect after processing
- Never repeat completed operations
- Use submission tool only when target is confirmed

### Processing Strategy
- If a tool directly produces the target output, use it immediately (e.g., shape_joint for shaped joint). 
- For indirect paths, follow acceptance rules in order of required outputs.

### Submission Guidance
- Use finish_work_order for local/product targets.
- Use deliver when the workpiece meets delivery acceptance criteria.
- Only submit when all acceptance rules are satisfied.

### Mandatory Checks
- Always use inspect to confirm available outputs before proceeding.
- Submit using finish_work_order when all target outputs are present.
- Follow acceptance rules strictly; do not skip steps when required outputs are available.

### Explicit Processing Sequence
- **Always start with `form_core`** to generate the formed core and reuse pre-existing `treated_core` if available.
- **Follow this sequence**: calibrate_bench → form_core → treat_core → activate_joint → shape_joint → assemble_unit → tune_unit → package_unit. Execute operations in this order to ensure dependency resolution.
- **Check available_outputs after each step** to verify prerequisites and avoid redundant processing.
- **Avoid repeating completed operations** to prevent workpiece destruction.
- **Submit only when all acceptance criteria outputs are present** (e.g., `formed_core`, `assemble_unit`, `package_unit`).

### Reference
Refer to references/workflow-patterns.md for detailed processing sequences and submission rules.

## Initial Steps
1. Always inspect the work order state first to confirm available outputs and remaining resources.
2. Verify the target output is directly producible by any tool (e.g., shape_joint directly produces the target).
