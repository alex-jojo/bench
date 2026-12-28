# Core Assembly and Delivery

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To assemble a unit using pre-existing core components, process joints, and deliver a qualified product.

## Possible Strategies
Leverage pre-existing treated and formed core outputs to assemble a unit, then sequentially process joints and package the final product for delivery.

## Retrieved Lessons
- **sequential-core-assembly-pattern**: Emphasizes sequential processing of core and joint steps.
- **dependency-w02-r02**: Confirms that `form_core` can be directly applied when `treat_core` is available.
- **dependency-w02-r08**: Validates that all required outputs for delivery are met through the specified sequence.

## Execution Checklist
1. **Assemble Unit**: Use `assemble_unit` with available `treat_core` and `form_core` to produce `assemble_unit`.
2. **Activate Joint**: Run `activate_joint` to produce `activated_joint` (required for `shape_joint`).
3. **Shape Joint**: Execute `shape_joint` using `activated_joint` to produce `shaped_joint`.
4. **Tune Unit**: Run `tune_unit` to produce `tuned_unit`.
5. **Package Unit**: Use `package_unit` to produce `packaged_unit`.
6. **Deliver Product**: Submit the completed product via `deliver` when all required outputs are present.

## Cautions
- Ensure all required outputs are generated before submission to avoid scrapping the workpiece.
- Maintain processing order to prevent invalid steps (e.g., `shape_joint` requires `activated_joint`).
- Verify resource availability (work units and calls) before executing each step.
- If `inspect` reveals missing prerequisites, adjust the sequence accordingly.