# Shaped Joint Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Direct-output-generation for shaped joint when starting with unprocessed stock.

## Possible Strategies
Execute the joint-shaping operation directly to produce the required output, then submit the result. This follows the direct-output-generation pattern validated in dependency-w01-r04, while adhering to the sequential-product-assembly-schema's validation framework.

## Retrieved Lessons
- **dependency-w01-r04**: Confirmed that `shape_joint` can be executed directly when the target is `output:shape_joint` and no prior processing is required. This avoids unnecessary steps like calibration or assembly.
- **sequential-product-assembly-schema**: Validates that single-step operations are acceptable when acceptance rules only require the final output.

## Execution Checklist
1. Confirm starting stock contains no prior processing outputs (as per task instruction).
2. Execute `shape_joint` operation to produce `output:shape_joint`.
3. Verify `output:shape_joint` appears in available_outputs.
4. Submit using `finish_work_order` tool.

## Cautions
- Ensure no prerequisite operations are required (e.g., `activate_joint` or `calibrate_bench`) unless explicitly mandated by acceptance rules.
- Avoid redundant operations that would consume work units or calls.
- If `shape_joint` fails, inspect available_outputs to confirm no prior processing conflicts.

Current observations and environment feedback always override this skill.