# Complete skill directory

## File SKILL.md

---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Identify target outputs from acceptance rules first. Follow this workflow: 1) Inspect starting_stock and target requirements 2) Execute only operations required for target outputs 3) Verify outputs via inspection after each step 4) Submit immediately upon completing required deliverables. Use finish_work_order for local targets, deliver for product orders. Always confirm available_outputs before processing. Check for pre-existing resources (e.g., treated_core in starting_stock) to avoid redundancy. Validate outputs after each operation to ensure prerequisites are met. Failure warning: Do not execute tools without confirmed inputs. Premature submission or missing outputs will scrap the workpiece.

### Key Strategies
- **Direct Tool Mapping**: Identify tools that directly produce target outputs (e.g., `calibrate_bench` → `output:calibrate_bench`) to minimize steps
- **Dependency Validation**: Verify starting_stock and prior outputs exist before processing
- **Sequential Prerequisite Fulfillment**: Complete core treatment (`treat_core`), joint activation (`activate_joint`), and assembly in order
- **Inspection Verification**: Use `inspect` after each major operation to confirm outputs
- **Single-Stage Submission**: Submit only after all required outputs are available
- **Critical Workflow Steps
  1. Treat core → activate joints → assemble unit → tune unit
  2. Validate all seven required operations are executed
  3. Avoid skipping core treatment, joint activation, or assembling incomplete units
- **Submission Strategy**: Use `finish_work_order` for product targets, `deliver` for local orders

For detailed patterns, see [references/workflow-patterns.md](references/workflow-patterns.md).


## Learning objective

## Prerequisite Verification
1. Use inspect to identify all required inputs for the target tool
2. Confirm starting_stock contains all mandatory prerequisites
3. Execute dependency steps in order dictated by prerequisite relationships
4. Never attempt a tool without verifying all required outputs are available

## Critical Workflow Steps
1. Inspect starting_stock and target requirements to identify direct dependencies
2. Execute tools that produce required outputs in a single operation when possible
3. Submit immediately after creating the final deliverable
4. Avoid intermediate steps when outputs are already available
5. Use target-specific tools (e.g., activate_joint for joint activation) to minimize steps
6. Reuse completed outputs from starting_stock or prior processing

## Workflow Execution Steps
1. Read `starting_stock` and target output requirements
2. Map target outputs to direct-producing tools (e.g., `form_core` → `output:form_core`)
3. Execute tools in dependency order: treat_core → shape_joint → activate_joint → assemble_unit → tune_unit → package_unit → inspect
4. After each step, use `inspect` to validate outputs and readiness for next operations
5. Submit via `deliver` or `finish_work_order` only when all acceptance rule outputs are confirmed available

## File references/workflow-patterns.md

## Dependency Chain Enforcement
- Process tools in prerequisite order (e.g., `form_core` → `treat_core`).
- Use `inspect` after each step to confirm outputs.

## Delivery Compliance Checklist
1. Check if `package_unit` is required for the delivery target.
2. Ensure all outputs in the acceptance rule are present before submission.

