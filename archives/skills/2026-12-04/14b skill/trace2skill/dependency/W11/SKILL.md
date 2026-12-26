# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer and follow processing sequences, reuse existing outputs, and validate completions using inspection. Prioritize required outputs systematically, avoid redundant processing, and confirm all acceptance rules are satisfied before submission.


## Key Workflow Principles

1. **Verify Prerequisites First**: Always check the target output's required inputs using the inspect tool before executing any operations.
2. **Minimize Non-Essential Steps**: Only perform operations directly required for the target output. Avoid steps that consume resources without contributing to the final product.
3. **Validate Dependencies with Inspection**: Use the inspect tool to confirm available outputs and ensure no missing prerequisites before proceeding with critical operations.
4. **Prioritize Resource Conservation**: Track remaining work units and avoid operations that waste resources unless explicitly required by the target's acceptance rules.


## Critical Workflow Steps
1. **Inspect first**: Always use `inspect` to verify available outputs before executing any tool.
2. **Verify dependencies**: Confirm all prerequisites for target tools (e.g., `shape_joint` requires `activate_joint`) are present.
3. **Avoid redundancy**: Skip tools that produce outputs already in starting_stock (e.g., `treat_core` if pre-existing).
4. **Map dependencies**: Use failure memories to explicitly outline required sequences for target outputs.


## Processing Sequence Rules
1. **Core Workflow**: Follow the sequence `form_core` → `treat_core` → `assemble_unit` → `package_unit`. Deviating from this sequence causes irreversible failures.
2. **Inspection Checkpoints**: After completing `form_core`, `treat_core`, and `assemble_unit`, run `inspect` to verify outputs are available before proceeding.
3. **Error Prevention Checklist**:
   - ❌ Do not run `assemble_unit` without confirming `form_core` and `treat_core` outputs exist
   - ❌ Do not execute `treat_core` without first completing `form_core`
   - ✅ Use `inspect` after each major operation to catch missing dependencies early
   - ✅ Prioritize foundational steps (core formation/treatment) before assembly/packaging

See [dependency-mapping](references/dependency-mapping.md) for examples of tool dependencies and execution order.


## Required Output Mapping
Refer to [acceptance rules reference](references/acceptance-rules.md) for deliverable-output dependencies. Key examples:
- Delivery requires: `output:package_unit`, `output:tune_unit`
- Local submission requires: `output:calibrate_bench`, `output:form_core`
- See [inspection procedure](references/inspection-procedure.md) for detailed steps to validate output presence and processing dependencies.


## Resource Optimization
Check starting_stock first. Reuse pre-existing outputs like activated joints to avoid redundant processing and conserve work units.


## Validation Before Submission
1. Run inspect to verify all required outputs are present
2. Check `episode_completed_operations` for full processing chain
3. Only use `deliver` or `finish_work_order` when all acceptance rules are satisfied


## Submission Verification
Before using `deliver`, inspect `available_outputs` to confirm all required components (treated core, shaped joint, calibrated fixture, tuned unit, formed core, assembled unit, packaged unit) are present.


## File references/acceptance-rules.md

---
name: acceptance-rules
description: Required output mappings for deliverables
---

# Acceptance Rule Reference

## Product Delivery Requirements
- `output:package_unit` (mandatory)
- `output:tune_unit` (mandatory)
- `output:shape_joint` (if applicable)
- `output:treat_core` (if applicable)

## Local Submission Requirements
- `output:calibrate_bench` (mandatory)
- `output:form_core` (mandatory)
- `output:activate_joint` (if applicable)

## Validation Workflow
1. Use `inspect` to list available_outputs
2. Cross-reference with target deliverable's required outputs
3. Complete missing operations before submission

## File references/dependency-mapping.md

---
name: dependency-mapping
description: Examples of tool dependencies and execution order for common work orders.
---

# Tool Dependency Mapping Guide

## Core Processing Chain
**Target:** `shape_joint`  
**Required Prerequisites:**  
1. `activate_joint` (must be executed before shaping)  
2. `assemble_unit` (provides structural base)  

**Invalid Sequence:**  
`shape_joint` → fails without `activate_joint`  

**Valid Sequence:**  
`activate_joint` → `shape_joint`  

## Redundancy Examples
**Starting Stock Contains:** `treat_core`  
**Avoid:** `form_core` → `treat_core` (wastes work units)  

## Inspection Checklist
Before executing any tool:  
1. Run `inspect` to list available_outputs  
2. Cross-reference with tool requirements  
3. Skip steps with pre-existing outputs

## File references/inspection-procedure.md

---
name: inspection-procedure
description: Detailed steps for verifying output presence and processing dependencies
---

# Inspection Procedure Checklist

## Mandatory Steps
1. **Call `inspect` immediately** after receiving the work order to read:
   - `available_outputs` (outputs already present in the workpiece)
   - `episode_completed_operations` (history of successful operations)

2. **Compare available_outputs with the target**:
   - If the target output is in `available_outputs`, use `finish_work_order` to submit
   - If not, proceed with required processing steps

3. **Before any processing**, verify:
   - The output is not already present in `available_outputs`
   - The operation's prerequisites are met (inputs are available)

4. **After each processing step**, re-inspect to confirm:
   - The new output was successfully created
   - No redundant outputs were generated

