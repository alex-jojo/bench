# Product Delivery Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Product-assembly-and-delivery workflow when starting_stock contains `output:treat_core` but other required outputs are missing.

## Possible Strategies
1. Confirm available outputs via inspection
2. Execute missing processing steps in sequence (form_core → calibrate_bench → assemble_unit → tune_unit → package_unit)
3. Submit via deliver tool after all required outputs are validated

## Retrieved Lessons
- **dependency-w09-r10**: Confirmed that `treat_core`, `form_core`, `calibrate_bench`, `assemble_unit`, `tune_unit`, and `package_unit` must be completed to satisfy delivery acceptance rules
- **sequential-prerequisite-fulfillment-for-product-assembly**: Validated that outputs must be generated in sequence with proper dependency fulfillment
- **dependency-w09-r02**: Confirmed need to execute `form_core` when output is missing from starting_stock

## Execution Checklist
1. **Inspect** to confirm `output:treat_core` is present in starting_stock
2. Execute **form_core** to generate required output (if not already present)
3. Execute **calibrate_bench** to produce calibrated fixture output
4. Execute **assemble_unit** to create assembly-station output
5. Execute **tune_unit** to generate tuning-station output
6. Execute **package_unit** to complete packaging-station output
7. **Inspect** again to confirm all required outputs are in available_outputs
8. Use **deliver** tool to submit completed product

## Cautions
- Do not repeat completed operations (repeats scrap workpiece)
- Ensure all delivery prerequisites are met before submission
- Verify work unit availability (24 units available, 6 required for this sequence)
- Maintain order of operations to avoid dependency failures
- If inspection shows outputs are already present, skip corresponding steps

Current observations and environment feedback always override this skill.