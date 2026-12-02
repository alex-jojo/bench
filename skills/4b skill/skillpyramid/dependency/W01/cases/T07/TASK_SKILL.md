# Product Delivery Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce and deliver a qualified product by leveraging existing starting stock outputs and required processing steps.

## Possible Strategies
1. **Calibrate Bench**: Ensure fixture calibration is performed to meet final delivery requirements.
2. **Assemble Unit**: Combine pre-treated core and formed core into a unit.
3. **Tune Unit**: Adjust the assembled unit to meet qualification standards.
4. **Package Unit**: Prepare the tuned unit for delivery.
5. **Deliver**: Submit the packaged unit for acceptance.

## Retrieved Lessons
- **product-creation-workflow**: Sequential decomposition of core/joint processing, assembly, and packaging.
- **dependency-w01-r08**: Calibration and tuning are independent but critical for final delivery.
- **dependency-w01-r05**: Starting stock includes treated core and formed core, reducing redundant processing.

## Execution Checklist
1. **Calibrate Bench**: Run calibration to prepare for assembly. (Requires: no prerequisites; available: none in starting stock)
2. **Assemble Unit**: Combine treated core and formed core. (Requires: treated_core, form_core; available: both in starting stock)
3. **Tune Unit**: Adjust the assembled unit. (Requires: assemble_unit; available: generated after step 2)
4. **Package Unit**: Prepare the tuned unit for delivery. (Requires: tune_unit; available: generated after step 3)
5. **Deliver**: Submit the packaged unit for acceptance. (Requires: package_unit; available: generated after step 4)

## Cautions
- **Resource Management**: Monitor work units and release candidates to avoid exhaustion.
- **Calibration Dependency**: Calibration may be required even if core components are pre-treated.
- **Order Sensitivity**: Ensure steps are completed in sequence; missing prerequisites (e.g., calibration) will fail delivery.
- **Starting Stock Utilization**: Leverage pre-existing outputs (treated_core, form_core) to minimize redundant processing.