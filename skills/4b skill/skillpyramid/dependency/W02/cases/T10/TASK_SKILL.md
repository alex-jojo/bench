# Product Delivery Sequential Processing Framework

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
To produce and deliver a qualified product by executing required tool operations in sequence, ensuring all necessary outputs are generated and submitted for acceptance.

## Possible Strategies
Execute the following steps in order: shape the joint, activate the joint, assemble the unit, tune the unit, package the unit, and submit for delivery. Ensure all prerequisites are met and resources are optimized.

## Retrieved Lessons
- **sequential-processing-pipeline**: Execute tools in sequence to generate required outputs.
- **product-acceptance-processing-pipeline**: Ensure all outputs in the acceptance rule are present before submission.
- **dependency-w02-r07**: Use the sequence activate_joint → shape_joint → assemble_unit → tune_unit when starting with treated_core.

## Execution Checklist
1. **Confirm Treated Core Availability**: The treated core is already present in the starting stock.
2. **Shape Joint**: Run `shape_joint` to produce the shaped joint output.
3. **Activate Joint**: Run `activate_joint` to produce the activated joint output.
4. **Assemble Unit**: Run `assemble_unit` to produce the assembly-station output.
5. **Tune Unit**: Run `tune_unit` to produce the tuning-station output.
6. **Package Unit**: Run `package_unit` to produce the packaging-station output.
7. **Submit for Delivery**: Use `deliver` to submit the product for acceptance once all outputs are complete.

## Cautions
- Missing prerequisites (e.g., form_core or calibrate_bench) will scrap the workpiece.
- Resource exhaustion (work units) will prevent processing steps.
- Repeating completed operations will result in failure.
- Ensure all outputs in the acceptance rule are present before submission.

Current observations and environment feedback always override this skill.