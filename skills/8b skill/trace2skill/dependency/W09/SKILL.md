---
name: workflow-dependency
description: Complete work orders using dependencies learned from the current instance's recorded experience.
---

# Workflow dependency skill

## Learning objective
Infer reusable processing and acceptance rules from the supplied work-order histories. Follow the public task/tool interface for the current work order.

Always verify prerequisites before processing: Check acceptance rules for required inputs. Follow sequential dependencies strictly - treat_core must complete before form_core. Avoid redundant steps by analyzing target requirements and starting_stock availability. Verify all prerequisite outputs are available before executing any processing tool. Use finish_work_order for local targets and deliver for product targets. Prioritize shaping/forming operations before assembly/activation to ensure calibration prerequisites are met. Inspect available_outputs after each operation to confirm completion. Never attempt to submit via processing tools - use only the specified submission tool (finish_work_order/deliver) when target outputs are fully available.


## New Section

## Workflow Validation Checklist
- [ ] Confirm all required outputs are in `available_outputs`
- [ ] Check for pre-existing components in `starting_stock`
- [ ] Validate processing order matches dependency rules
- [ ] Final inspection before delivery
## Critical Workflow Checks
- **Prerequisite Validation**: Confirm all required inputs are available via inspect or starting_stock
- **Dependency Sequence**: Process steps in order inferred from tool dependencies (e.g., form_core before assemble_unit)
- **Redundancy Check**: Skip operations whose outputs are already present in starting_stock or intermediate results
- **Preprocessing Check**: Before executing assemble_unit, ensure form_core is completed
- **Inspection Step**: After every 2 tools, run inspect to verify output availability
- **Submission Guard**: Final step must be inspect + confirmation of all delivery requirements
- **Calibration Prerequisites**: Ensure calibrate_bench is completed before activation/joining operations

### Key Workflow Patterns
1. **Prioritize Required Outputs**: Identify mandatory outputs from the target's acceptance rule and process them first (e.g., shape_joint, calibrate_bench, treat_core)
2. **Inspect Progress**: Use inspect to validate intermediate outputs and avoid redundant processing
3. **Submit Immediately**: Submit as soon as all required outputs are available to minimize calls

### Processing Sequence
Follow this order: treat_core → form_core → shape_joint → assemble_unit → tune_unit → package_unit

### Correct Submission
- Use finish_work_order for local/product targets
- Use deliver only for delivery orders
- Confirm acceptance rules match the target before submission
