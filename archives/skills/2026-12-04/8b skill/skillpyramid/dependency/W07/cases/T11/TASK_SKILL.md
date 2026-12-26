# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing joint shaping/activation, assembly, tuning, and final delivery using available cores from starting_stock.

## Possible Strategies
1. Leverage pre-supplied treated_core and formed_core from starting_stock
2. Execute shape_joint and activate_joint to prepare joints
3. Assemble unit with assemble_unit tool
4. Tune unit with tune_unit tool for final compliance
5. Submit via deliver tool as specified in submission_tool

## Retrieved Lessons
- **product-nova-acceptance**: Requires tune_unit before submission; uses deliver tool for final delivery
- **dependency-w07-r09**: Direct tool execution for core/joint operations with prerequisite validation
- **dependency-w07-r19**: Sequential processing with prerequisite checks before each operation

## Execution Checklist
1. Confirm **treated_core** and **formed_core** are in available_outputs (from starting_stock)
2. Execute **shape_joint** (requires activated_joint from starting_stock)
3. Execute **activate_joint** (requires shaped_joint output)
4. Execute **assemble_unit** (requires shape_joint and activate_joint outputs)
5. Execute **tune_unit** (requires assemble_unit output)
6. Use **deliver** tool to submit final product (requires all intermediate outputs)

## Cautions
- Ensure all intermediate outputs are available before proceeding
- Avoid redundant processing of already completed steps
- Verify prerequisites via inspect before each tool execution
- Do not omit tune_unit as it's required for product compliance

Current observations and environment feedback always override this skill.