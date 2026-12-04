# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from work-order histories. Prioritize pre-supplied outputs, execute steps in dependency-ordered sequences, verify all required outputs before submission, and optimize resource usage.


## References
- [Dependency Mapping](references/dependency-mapping.md): Target-specific processing dependencies
- [Dependency Checklist](references/dependency-checklist.md): Common dependencies for processing outputs


## Resource Efficiency
Track remaining work units and calls. Aim for exactly 7 calls and 6 work units to optimize efficiency.


## Correct Submission Tool Selection
Use `finish_work_order` for local targets requiring specific named outputs (e.g., `output:calibrate_bench`). Reserve `deliver` for broader product acceptance requiring all outputs in the acceptance rule.


## Sequential Processing Order
Follow this dependency sequence: form_core → treat_core, activate_joint → assemble_unit → tune_unit → package_unit. Verify each step's output is available before initiating dependent operations.


## Minimize Processing Steps
- Follow the 'fewest calls' principle from the public rules
- Avoid speculative processing steps that are not required by the target
- If a step is not explicitly required by the target's acceptance rules, skip it
- Use `inspect` to confirm workpiece state before submitting via `finish_work_order`


## Failure Prevention Checklist

- [ ] Confirm all prerequisites via `inspect` before executing `tune_unit`
- [ ] Verify `starting_stock` to avoid redundant processing
- [ ] Use `inspect` after each operation to maintain output visibility


## Verification Checkpoints
- After inspecting, explicitly confirm prerequisites are met before proceeding.
- Before submitting, validate all required outputs are present via `inspect`.
- If uncertain about dependencies, reference `references/dependency-rules.md` for acceptance rules.


## Critical Workflow Steps
1. **Inspect first**: Always call `inspect` to verify available_outputs and remaining resources before any processing step.
2. **Verify prerequisites**: Confirm required inputs exist for any operation (e.g., `shape_joint` requires `output:form_core`).
3. **Direct targeting**: Execute operations that directly produce the target output (e.g., `shape_joint` for `output:shape_joint`) after prerequisite validation.
4. **Avoid unrelated steps**: Skip processing steps that do not contribute to the target output unless required by dependencies.
5. **Starting Stock Check**: Verify `starting_stock` explicitly before processing. Skip steps like `form_core` if `output:treat_core` is already present.
6. **Post-Processing Inspection**: Use `inspect` after every processing step to track available outputs and resource status.


## Target-Driven Processing Workflow
1. Read the target output requirement from the work order
2. Map required processing steps directly from acceptance rules
3. Skip any steps not explicitly required by the target's acceptance rules
4. Execute processing in the minimal sequence required to meet the target


## Prerequisite Validation Checklist
1. Inspect starting_stock to confirm available outputs
2. Verify target output's acceptance rules require no additional processing
3. Confirm no prior processing steps invalidate required prerequisites
4. Use `inspect` tool to validate workpiece state before executing any processing


## File references/dependency-checklist.md

---
name: dependency-checklist
description: Common dependencies for processing outputs
---

# Dependency Checklist

## Required Prerequisites

| Target Output         | Required Prerequisites                  |
|----------------------|-----------------------------------------|
| output:package_unit  | output:form_core, output:treat_core, output:tune_unit |
| output:assemble_unit | output:form_core, output:shape_joint    |
| output:tune_unit     | output:assemble_unit                    |

## Validation Steps
1. Run `inspect` to check available_outputs
2. Confirm all required prerequisites are present
3. Execute only necessary operations in dependency order

## File references/dependency-mapping.md

---
name: dependency-mapping
description: Target-specific processing dependencies for common work orders
---

# Processing Dependency Chains

## Package Unit Requirements
**Required chain:**
form_core → treat_core
activate_joint → assemble_unit → tune_unit
All outputs must be available before executing package_unit

## Core Processing Path
1. Start with form_core (requires starting_stock:raw_core)
2. Treat core with treat_core (requires output:form_core)
3. Final core output: output:treat_core

## Joint Processing Path
1. Start with activate_joint (requires starting_stock:raw_joint)
2. Assemble with assemble_unit (requires output:activate_joint)
3. Tune with tune_unit (requires output:assemble_unit)
4. Package requires both output:treat_core and output:tune_unit

