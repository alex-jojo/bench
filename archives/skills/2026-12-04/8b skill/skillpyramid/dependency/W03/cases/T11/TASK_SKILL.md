# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product using available cores and joints and deliver it when all requirements are met.

## Possible Strategies
Sequentially execute core assembly and joint shaping, then submit the product for delivery.

## Retrieved Lessons
- **product-luma-assembly**: Direct tool execution for core steps using activate_joint, shape_joint, assemble_unit, and finish_work_order.
- **sequential-processing-product-luma**: Ordered tool execution with shape_joint, treat_core, form_core, assemble_unit, and finish_work_order.
- **dependency-w03-r12**: Joint activation before shaping, ensuring activate_joint is present before shape_joint.

## Execution Checklist
1. **Shape Joint**: Run `shape_joint` to produce `output:shape_joint` (since `output:activate_joint` is already present in starting stock).
2. **Assemble Unit**: Run `assemble_unit` to produce `output:assemble_unit` using the shaped joint and available cores.
3. **Deliver**: Submit the assembled product using the `deliver` tool to complete the work order.

## Cautions
- Ensure all prerequisites are available before tool execution.
- Avoid repeating completed operations.
- Use `deliver` for submission as specified in the task's submission tool.