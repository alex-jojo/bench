# Product Assembly and Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble and deliver a qualified product when the treated core output is preloaded in starting_stock, following interdependent processing steps with resource constraints.

## Possible Strategies
Leverage preloaded treated core output, execute remaining assembly steps in dependency order (form_core → shape_joint → assemble_unit → calibrate_bench → tune_unit → package_unit), verify completion via inspection, and finalize with delivery.

## Retrieved Lessons
- **product-assembly-delivery-workflow**: Sequential processing requires form_core (after treated core), shape_joint, assemble_unit, calibrate_bench, tune_unit, and package_unit to satisfy delivery acceptance rules.
- **dependency-w08-r07**: Reuse preloaded treated core output without reprocessing; execute only missing steps in dependency order.
- **dependency-w08-r03**: Optimize calls by avoiding redundant inspection steps and ensuring work unit constraints are met.

## Execution Checklist
1. **Confirm Starting Stock**: Use `inspect` to verify `output:treat_core` is present in starting_stock.
2. **Form Core**: Execute `form_core` (requires `output:treat_core` as input) to produce `output:form_core`.
3. **Shape Joint**: Execute `shape_joint` to produce `output:shape_joint`.
4. **Assemble Unit**: Execute `assemble_unit` (requires `output:form_core` and `output:shape_joint`) to produce `output:assemble_unit`.
5. **Calibrate Bench**: Execute `calibrate_bench` to produce `output:calibrate_bench`.
6. **Tune Unit**: Execute `tune_unit` (requires `output:assemble_unit` and `output:calibrate_bench`) to produce `output:tune_unit`.
7. **Package Unit**: Execute `package_unit` (requires `output:tune_unit`) to produce `output:package_unit`.
8. **Verify Completion**: Use `inspect` to confirm all required outputs (`output:form_core`, `output:shape_joint`, `output:assemble_unit`, `output:calibrate_bench`, `output:tune_unit`, `output:package_unit`) are available.
9. **Deliver Product**: Execute `deliver` to submit the qualified product for delivery acceptance.

## Cautions
- Avoid reprocessing completed steps (e.g., re-running `form_core` after it has produced `output:form_core`) to prevent irreversible workpiece scrapping.
- Verify output dependencies before proceeding (e.g., `assemble_unit` requires `output:form_core` and `output:shape_joint`).
- Monitor work_units to ensure sufficient resources remain for final steps (24 units available; 6 steps required).
- Do not skip steps like `calibrate_bench` or `tune_unit` unless explicitly confirmed as non-critical by acceptance rules (untested possibility).

Current observations and environment feedback always override this skill.