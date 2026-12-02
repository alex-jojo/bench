# Product Delivery Workflow with Pre-Treated Core

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product using pre-treated core stock, ensuring all required outputs are met through sequential tool execution.

## Possible Strategies
1. Leverage the pre-treated core stock to minimize redundant processing
2. Execute joint activation and shaping to prepare components for assembly
3. Assemble unit with available components
4. Tune and package the final product
5. Submit for delivery using the designated tool

## Retrieved Lessons
- **Core Preparation**: Use `treat_core` from starting stock, skip `form_core` as it's not required for delivery
- **Joint Processing**: Execute `activate_joint` and `shape_joint` to prepare joints for assembly
- **Assembly Requirements**: Ensure `assemble_unit` is performed after joint processing
- **Final Steps**: Include `tune_unit` for compliance and `package_unit` for delivery readiness
- **Submission**: Use `deliver` tool for final product acceptance

## Execution Checklist
1. **Verify Core Stock**: Confirm `treat_core` is available in `available_outputs` (already present)
2. **Activate Joint**: Run `activate_joint` to produce `output:activate_joint`
3. **Shape Joint**: Execute `shape_joint` to generate `output:shape_joint`
4. **Assemble Unit**: Perform `assemble_unit` with available components
5. **Tune Unit**: Run `tune_unit` to ensure compliance
6. **Package Unit**: Execute `package_unit` for delivery readiness
7. **Deliver Product**: Use `deliver` tool to submit for delivery acceptance

## Cautions
- Ensure all prerequisites are met before executing each tool to avoid workpiece scrapping
- Do not repeat completed operations
- Verify `available_outputs` after each step using `inspect` if needed
- Use `deliver` tool for submission, not `finish_work_order`
- Monitor remaining work units (24 available) and calls (32 remaining)
Current observations and environment feedback always override this skill.