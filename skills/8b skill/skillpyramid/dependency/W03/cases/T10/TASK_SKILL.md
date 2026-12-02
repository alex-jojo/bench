# Product Delivery Sequence with Sequential Processing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by sequentially executing core processing steps using the treated core from starting stock, then submitting via the correct delivery tool.

## Possible Strategies
1. Use direct tool execution for core steps as demonstrated in product-luma-assembly
2. Follow sequential processing order from dependency-w03-r20 while respecting starting stock availability
3. Validate outputs at each stage using inspection before proceeding

## Retrieved Lessons
- **product-luma-assembly**: Activated joint and shaped joint are critical prerequisites for assembly
- **dependency-w03-r20**: Delivery requires complete outputs from core treatment, shaping, assembly, and tuning
- **sequential-processing-product-luma**: Tool execution must follow strict order with no skipped steps
- **direct-tool-execution**: Atomic operations are valid when prerequisites are confirmed

## Execution Checklist
1. **Confirm Treated Core Availability**  
   - Starting stock includes `output:treat_core` (no action required)

2. **Shape Joint**  
   - Execute `shape_joint` to produce `output:shape_joint`  
   - Cost: 1 work unit  
   - Remaining calls: 31  
   - Resources: 23 work units left

3. **Assemble Unit**  
   - Execute `assemble_unit` using `output:treat_core` and `output:shape_joint`  
   - Cost: 1 work unit  
   - Remaining calls: 30  
   - Resources: 22 work units left

4. **Tune Unit**  
   - Execute `tune_unit` to finalize product quality  
   - Cost: 1 work unit  
   - Remaining calls: 29  
   - Resources: 21 work units left

5. **Package Unit**  
   - Execute `package_unit` to prepare for delivery  
   - Cost: 1 work unit  
   - Remaining calls: 28  
   - Resources: 20 work units left

6. **Final Inspection**  
   - Run `inspect` to verify all outputs are available  
   - Confirm `output:assemble_unit`, `output:tune_unit`, and `output:package_unit`  
   - No cost for inspection

7. **Submit for Delivery**  
   - Execute `deliver` to submit the completed product  
   - Use specified submission tool `deliver` from task parameters  
   - No work unit cost for submission

## Cautions
- **Prerequisite Dependency**: `shape_joint` must complete before `assemble_unit`  
- **Work Unit Limit**: 24 work units available - 7 steps will consume 7 units  
- **Submission Tool**: Must use `deliver` instead of `finish_work_order` as specified in task parameters  
- **No Redundant Processing**: Avoid reprocessing `treat_core` from starting stock  
- **Order Sensitivity**: Steps must follow exact sequence to prevent workflow failure