# Form Core Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Single-step core processing to fulfill a target requiring output:form_core when no prior processing exists in the starting stock.

## Possible Strategies
1. Verify starting stock contains no prior processing outputs.
2. Execute core-treatment (treat_core) to generate prerequisite output:treat_core.
3. Execute core-forming (form_core) to generate target output:form_core.
4. Submit via finish_work_order after verification.

## Retrieved Lessons
- **dependency-w08-r02**: Form core output requires treat_core as a prerequisite, inferred from successful trajectories where treat_core was executed before form_core.
- **dependency-w08-r20**: Starting stock verification is critical to avoid reprocessing errors; confirms no redundant operations are needed.
- **product-assembly-delivery-workflow**: Sequential processing patterns show that core treatment precedes core forming in manufacturing workflows.

## Execution Checklist
1. **Inspect** to confirm no existing outputs in starting stock (e.g., output:treat_core or output:form_core).
2. If output:treat_core is missing, **execute treat_core** (consumes 1 work unit, 1 call).
3. **Execute form_core** (consumes 1 work unit, 1 call) to produce required output.
4. **Inspect** again to verify output:form_core is available in available_outputs.
5. **Submit** using finish_work_order tool to complete the work order.

## Cautions
- Repeating treat_core or form_core after successful execution will scrap the workpiece.
- Ensure work_units ≥ 2 before starting (1 for treat_core, 1 for form_core).
- Always verify submission tool compatibility (finish_work_order is correct for local targets like output:form_core).
- If starting_stock unexpectedly contains output:treat_core, skip treat_core step to avoid scrapping.

Current observations and environment feedback always override this skill.