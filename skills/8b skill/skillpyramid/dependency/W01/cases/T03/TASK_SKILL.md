# Product Nova Assembly Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a product-nova by executing direct single-output processing for required operations using pre-existing treated core, activated joint, and formed core from starting stock. Ensure all required outputs are completed before submission.

## Possible Strategies
1. Execute direct processing for shape_joint (requires activated joint from starting stock)
2. Run assemble_unit to combine core and joint components
3. Perform tune_unit for final calibration
4. Verify all required outputs are available via inspection
5. Submit finished product-nova using finish_work_order

## Retrieved Lessons
- Use direct-single-output-processing for shape_joint, assemble_unit, and tune_unit when prerequisites are met
- Leverage existing starting stock (treated core, activated joint, formed core) to avoid redundant processing
- Ensure all required outputs are available before submission to prevent irreversible failures

## Execution Checklist
1. Confirm starting stock contains: treated_core, activated_joint, formed_core
2. Execute shape_joint (no prerequisites needed) 
3. Run assemble_unit to produce assembly-station output
4. Perform tune_unit for final calibration
5. Inspect available_outputs to verify all required outputs are present
6. Submit using finish_work_order after confirming completion

## Cautions
- Do not repeat completed operations or process with missing prerequisites
- Monitor remaining work units (24 available) and calls (32 remaining)
- Verify product-nova acceptance rules are fully satisfied before submission
- Avoid using calibrate_bench or package_unit unless explicitly required by acceptance rules

Current observations and environment feedback always override this skill.