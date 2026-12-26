# Produce Activated Joint Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the activated joint output (`output:activate_joint`) by directly executing the `activate_joint` tool when prerequisites (treated core and calibrated fixture) are already available in starting stock.

## Possible Strategies
1. Confirm starting_stock contains required inputs (`treat_core`, `calibrate_bench`)
2. Execute `activate_joint` directly to produce `output:activate_joint`
3. Submit completed workpiece using `finish_work_order`

## Retrieved Lessons
- **direct-tool-execution**: Execute single tool directly for target output without prerequisites
- **dependency-w03-r12**: `activate_joint` must be completed before any shaping operations (though not required here)
- **product-luma-assembly**: Use direct tool execution for core steps when prerequisites are met

## Execution Checklist
- [ ] Verify `treat_core` and `calibrate_bench` are present in starting_stock
- [ ] Execute `activate_joint` to produce `output:activate_joint`
- [ ] Inspect `available_outputs` to confirm `output:activate_joint` is generated
- [ ] Submit using `finish_work_order` when target output is confirmed

## Cautions
- Ensure prerequisites are explicitly stated in starting_stock before execution
- Monitor remaining work_units (1 call = 1 work unit; 24 available)
- Avoid redundant operations - no calibration or assembly required for this target
- Verify `output:activate_joint` is available before submission

Current observations and environment feedback always override this skill.