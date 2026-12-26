# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Deliver a qualified product by completing missing processing steps and validating all delivery prerequisites when some outputs are preloaded in the starting stock.

## Possible Strategies
1. Inspect to confirm availability of preloaded outputs (treated_core, formed_core)
2. Execute missing steps in logical sequence: shape_joint → calibrate_bench → tune_unit → assemble_unit → package_unit
3. Submit via deliver tool once all delivery prerequisites are validated

## Retrieved Lessons
- **workflow-composition-for-output-production**: Confirms the need to validate prerequisites and execute processing steps in dependency-ordered sequence
- **dependency-w11-r20**: Highlights the importance of inspecting preloaded outputs before attempting new processing
- **dependency-w11-r10**: Establishes a verified sequence of operations (shape_joint → calibrate_bench → tune_unit → assemble_unit → package_unit → deliver) that satisfies product delivery requirements

## Execution Checklist
1. **Inspect** to confirm availability of treated_core and formed_core in starting_stock
2. **Execute shape_joint** (requires no inputs, produces shaped joint output)
3. **Execute calibrate_bench** (produces calibrated fixture output)
4. **Execute tune_unit** (produces tuning-station output)
5. **Execute assemble_unit** (requires shaped joint and calibrated fixture outputs)
6. **Execute package_unit** (requires assembled unit output)
7. **Deliver** via deliver tool after confirming all required outputs are available

## Cautions
- Avoid repeating completed operations (e.g., treat_core or form_core) to prevent scrapping the workpiece
- Monitor work_units consumption (24 available) and remaining_calls (32) to ensure sufficient resources
- Verify all delivery prerequisites are met before submission (inspect after each step to confirm outputs are generated)
- If any step fails, inspect to diagnose missing prerequisites before retrying

Current observations and environment feedback always override this skill.