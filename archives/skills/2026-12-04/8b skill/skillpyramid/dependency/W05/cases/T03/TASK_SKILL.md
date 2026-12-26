# Produce Formed Core Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Produce the formed core output directly when no prior processing has been performed on the supplied stock.

## Possible Strategies
Execute the `form_core` tool to generate the required output, then submit using `finish_work_order`.

## Retrieved Lessons
- **dependency-w05-r02**: Direct formed core production is valid when starting stock does not include `output:form_core` and no prior processing has been performed.
- **sequential-processing-for-product-delivery**: Core formation is a foundational step but may require additional steps in more complex workflows.

## Execution Checklist
1. **Run Core Formation**: Execute `form_core` to produce `output:form_core` (no prerequisites required based on starting stock conditions).
2. **Verify Output Availability**: Use `inspect` to confirm `output:form_core` is available.
3. **Submit Workpiece**: Use `finish_work_order` to submit the completed workpiece, as the target is a local order requiring `output:form_core`.

## Cautions
- Assumes `form_core` requires no inputs. If prerequisites exist, additional steps may be needed.
- Ensure sufficient work units (24 available) and remaining calls (32) to complete the task without resource exhaustion.

Current observations and environment feedback always override this skill.