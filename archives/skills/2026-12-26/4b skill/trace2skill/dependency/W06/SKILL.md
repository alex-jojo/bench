---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

### Input Validation
Before calling any processing tool, verify all required inputs are present in available_outputs. Use the `inspect` tool to confirm prerequisites.

### Prerequisite Order
Process tools in sequence that satisfies dependencies: form_core → treat_core → assemble_unit → shape_joint → package_unit → tune_unit.

### Output Reuse
Always reuse available starting stock outputs and previous processing results as inputs to minimize steps and avoid failures.

### Workflow Checklist
1. Inspect available outputs and remaining resources
2. Confirm all required outputs from acceptance rules are present
3. Execute operations in dependency order
4. Submit when target outputs are fully available

### Validation Check
Ensure all acceptance rule outputs are present before submission

## Prerequisite Checks
Before calling any tool, always inspect available_outputs to confirm all required inputs are present. For shape_joint, ensure output:treat_core and output:form_core are available.

## Processing Order
Complete form_core before shape_joint to satisfy prerequisites. Use inspect after each step to verify progress.

### Key Steps
1. Use `inspect` to verify all required inputs are available before any processing
2. Process in order: form_core → treat_core → assemble_unit → shape_joint → package_unit → tune_unit
3. Only submit when `inspect` confirms all acceptance rule outputs are realized

### Prerequisite Check
Always check `available_outputs` and `episode_completed_operations` before calling any processing tool.
