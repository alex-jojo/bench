# Product-Orion Assembly Workflow

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Assemble a qualified product-orion by executing required processing steps on pre-existing treated core and shaped joint outputs.

## Possible Strategies
1. Execute `tune_unit` to ensure functional alignment (prerequisite for assembly)
2. Run `assemble_unit` to combine treated core with other components
3. Verify all required outputs via inspection
4. Submit completed product-orion using `finish_work_order`

## Retrieved Lessons
- **dependency-w12-r07**: Requires `tune_unit` before assembly; confirms `assemble_unit` depends on `form_core` and `treat_core` (already present in starting stock)
- **dependency-w12-r01**: Direct execution of `treat_core` is valid when inputs are available (already satisfied)
- **dependency-w12-r02**: Core formation from treated stock is valid (already satisfied)

## Execution Checklist
1. **Execute** `tune_unit` to produce tuning-station output
2. **Verify** `tune_unit` output via `inspect` (confirm resource availability)
3. **Execute** `assemble_unit` to combine treated core with other components
4. **Inspect** to confirm `assemble_unit` output is available
5. **Submit** using `finish_work_order` for product-orion acceptance

## Cautions
- Ensure `tune_unit` is executed before assembly (critical prerequisite)
- Do not re-process already available outputs (e.g., `form_core`, `treat_core`)
- Verify all required outputs are present before submission
- Monitor remaining work units (24 available) and calls (32 remaining)
Current observations and environment feedback always override this skill.