# Form Core Output Generation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Core Formation: Generate the required `output:form_core` when no prior processing has been performed on the starting stock.

## Possible Strategies
Directly execute the `form_core` tool to generate the required output, as no prerequisites are mandated by the acceptance rules for this specific target.

## Retrieved Lessons
- **core-formation-and-assembly-prerequisites**: Provides foundational core output generation logic, but only required when additional assembly outputs are needed.
- **dependency-w10-r02**: Confirms that `form_core` can be produced directly when not already present in the starting stock, without requiring intermediate steps like `treat_core`.

## Execution Checklist
1. Confirm starting stock has no prior processing (as indicated by `starting_stock` status).
2. Run `form_core` tool to produce `output:form_core`.
3. Run `inspect` to verify availability of `output:form_core`.
4. Submit via `finish_work_order` once target output is confirmed.

## Cautions
- Ensure no prior operations are mistakenly assumed; verify starting_stock status before proceeding.
- Avoid over-consumption of work_units by confirming single-step sufficiency.
- This skill assumes no additional prerequisites are required for the `output:form_core` target.

Current observations and environment feedback always override this skill.