# Product-Nova Manufacturing

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assembly-driven manufacturing to produce a qualified *product-nova* using the treated core from starting stock and required processing steps.

## Possible Strategies
1. **Form the core** using the available treated core (even though it's already present in starting stock, as per dependency-w07-r07).
2. **Shape the joint** to prepare for activation.
3. **Activate the joint** to ensure proper functionality.
4. **Assemble the unit** using the shaped joint and formed core.
5. **Tune the unit** to finalize adjustments.
6. **Package the unit** if required by acceptance rules (though dependency-w07-r17 indicates potential prerequisites may be unobserved).
7. **Submit the finished product** via `finish_work_order` to confirm completion.

## Retrieved Lessons
- **assembly-driven-manufacturing**: Sequential workflow for core preparation, joint shaping, assembly, calibration, and packaging.
- **dependency-w07-r07**: Form_core is required even if treated core is present.
- **dependency-w07-r17**: Packaging may fail if unobserved prerequisites exist, but this is not confirmed in the current context.

## Execution Checklist
1. **Form the core** (`form_core`) to generate `output:form_core` (required for downstream steps).
2. **Shape the joint** (`shape_joint`) to prepare for activation.
3. **Activate the joint** (`activate_joint`) to ensure joint functionality.
4. **Assemble the unit** (`assemble_unit`) using the shaped joint and formed core.
5. **Tune the unit** (`tune_unit`) to finalize adjustments.
6. **Package the unit** (`package_unit`) if required by acceptance rules (verify prerequisites via `inspect`).
7. **Submit** the product via `finish_work_order` when all required outputs (`output:assemble_unit`, `output:tune_unit`) are confirmed.

## Cautions
- Ensure all steps are performed in order; missing steps cause workflow failure.
- Monitor work_units and remaining_calls to avoid overuse.
- If packaging fails, investigate unobserved prerequisites (e.g., calibration or joint activation) before retrying.
- The `finish_work_order` submission is valid only when all required outputs (`product-nova`) are achieved.