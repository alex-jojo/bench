# Tune-Station Output Creation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the tuning-station output (`output:tune_unit`) by executing the tuning station process when required core components (treated and formed cores) are already present in starting stock.

## Possible Strategies
Leverage the pre-existing treated_core and formed_core from starting stock to directly run the tuning station process. This bypasses prior core-forming or treatment steps, as required outputs are already available. Follow the sequential-core-processing-workflow's principle of interdependent steps but skip non-essential prerequisites when inputs are pre-supplied.

## Retrieved Lessons
- **product-processing-workflow**: Sequential core processing with interdependent outputs.
- **sequential-core-processing-workflow**: Core components (treated_core, formed_core) must be available for downstream processing.
- **dependency-w09-r08**: Pre-existing starting stock (treated_core, formed_core) allows direct execution of tuning station without prior steps.

## Execution Checklist
1. **Verify Inputs**: Confirm `output:treated_core` and `output:formed_core` are present in `available_outputs` (already supplied in starting stock).  
2. **Execute Tuning Station**: Run `tune_unit` to produce `output:tune_unit`.  
3. **Submit Output**: Use `finish_work_order` to submit the completed product for acceptance.  

## Cautions
- Ensure no missing prerequisites: If `treated_core` or `formed_core` is absent, the workpiece is permanently scrapped.  
- Confirm `tune_unit` has sufficient work units (24 available, 1 required).  
- Only use `finish_work_order` when `output:tune_unit` is fully generated.  
- Avoid reordering steps that violate interdependent output rules (e.g., skipping calibration or assembly).  
- Current observations override this skill; adjust steps if unexpected outputs or constraints arise.