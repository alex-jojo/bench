# Product-Luma Assembly with Pre-validated Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified `product-luma` using pre-validated core components and fixtures, following required processing sequence and submission protocol

## Possible Strategies
1. Confirm availability of pre-validated components (formed core, treated core, activated joint, calibrated fixture)
2. Execute required assembly operations in sequence: shape_joint → assemble_unit
3. Verify all product-luma acceptance criteria through inspection
4. Submit via finish_work_order when all requirements are met

## Retrieved Lessons
- From dependency-w03-r10: Assemble Product-Luma with Joint Activation and Shaping (confirms sequence: activate_joint → shape_joint → assemble_unit, though activate_joint is already validated)
- From dependency-w03-r09: Product-Luma Assembly Workflow with Prerequisite Validation (defines verification pattern for final submission)
- From dependency-w03-r06: Calibrate Fixture for Target Output (confirms inspection pattern for validating prerequisites)

## Execution Checklist
1. [inspect] Confirm availability of pre-validated components: formed core, treated core, activated joint, calibrated fixture
2. [inspect] Verify no prior execution of shape_joint or assemble_unit
3. [shape_joint] Execute joint shaping to produce shaped joint output (requires activated joint as prerequisite)
4. [inspect] Confirm shaped joint output is available
5. [assemble_unit] Execute unit assembly to produce product-luma (requires shaped joint and pre-validated core components)
6. [inspect] Verify product-luma is available in available_outputs
7. [finish_work_order] Submit completed product-luma when all acceptance criteria are satisfied

## Cautions
- Avoid reprocessing already-validated components (e.g., re-running activate_joint or calibrate_bench)
- Ensure work_units ≥ 2 (required for shape_joint and assemble_unit operations)
- Verify submission tool compatibility: finish_work_order is required for product-luma delivery
- If any step fails, inspect remaining resources and available_outputs before retrying

Current observations and environment feedback always override this skill.