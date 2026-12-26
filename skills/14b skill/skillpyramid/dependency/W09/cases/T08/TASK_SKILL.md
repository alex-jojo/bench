# Product Delivery Sequence Planning

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Manufacturing-assembly-delivery workflow where outputs must be generated in sequence to satisfy downstream operations and submission criteria.

## Possible Strategies
1. Verify current available outputs via inspection
2. Generate missing core components (treat_core → form_core)
3. Assemble functional unit (assemble_unit)
4. Calibrate and tune (calibrate_bench → tune_unit)
5. Package completed unit (package_unit)
6. Execute final delivery submission (deliver)

## Retrieved Lessons
- **Form Core When Required Output Is Missing**: If `output:form_core` is not present in starting stock, execute `form_core` after `treat_core` (dependency-w09-r02)
- **Sequential Prerequisite Fulfillment**: Outputs must be generated in sequence with dependencies (sequential-prerequisite-fulfillment-for-product-assembly)
- **Product Delivery Sequence**: Complete `treat_core`, `form_core`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` in sequence (dependency-w09-r10)

## Execution Checklist
1. **Inspect** to confirm available outputs (starting_stock shows only `output:activate_joint` is present)
2. **Execute treat_core** if missing (required for form_core)
3. **Execute form_core** if missing (required for assembly)
4. **Execute calibrate_bench** if missing (required for assembly validation)
5. **Execute assemble_unit** if missing (core assembly step)
6. **Execute tune_unit** if missing (final unit tuning)
7. **Execute package_unit** if missing (final packaging)
8. **Deliver** via `deliver` tool only when all required outputs are confirmed in available_outputs

## Cautions
- Avoid repeating completed operations (single-use processing rule)
- Ensure work units are sufficient for remaining steps (24 units available)
- Validate output dependencies before submission (inspect after each critical step)
- Do not skip steps in the sequence (may invalidate downstream operations)

Current observations and environment feedback always override this skill.