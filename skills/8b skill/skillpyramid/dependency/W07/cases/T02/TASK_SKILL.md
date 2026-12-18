# Form Core Directly

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Generate the `output:form_core` directly from raw stock when no prior processing steps are needed, using the `form_core` tool and submitting via `finish_work_order`.

## Possible Strategies
1. Confirm starting stock has no prior processing steps
2. Use `inspect` to verify available work units and starting stock state
3. Execute `form_core` to produce the required output
4. Submit via `finish_work_order` for local order acceptance

## Retrieved Lessons
- **dependency-w07-r02**: Direct core formation from untreated stock is possible when `output:treat_core` is not required
- **dependency-w07-r01**: Standalone output generation through direct tool invocation works when target is a terminal process
- **product-delivery-workflow**: `form_core` is a foundational step that may precede assembly but is standalone for core-only targets

## Execution Checklist
- [ ] `inspect` to confirm starting_stock has no prior processing
- [ ] Verify `work_units` ≥ 24 (minimum required for `form_core`)
- [ ] Execute `form_core` to produce `output:form_core`
- [ ] `inspect` again to confirm `output:form_core` is in `available_outputs`
- [ ] Submit via `finish_work_order` when target is a local order requiring only `output:form_core`

## Cautions
- Ensure no hidden prerequisites exist (e.g., calibration steps not documented in this instance)
- Verify `form_core` does not require implicit dependencies like `treat_core` despite starting stock absence
- Confirm `finish_work_order` is the correct submission tool for local orders, not `deliver`

Current observations and environment feedback always override this skill.