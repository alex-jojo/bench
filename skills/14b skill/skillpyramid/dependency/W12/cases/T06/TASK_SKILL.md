# Form Core Output Production

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Core-formation when starting with unprocessed stock, producing `output:form_core` as the target.

## Possible Strategies
Directly execute the core-forming station to produce the required output since no prerequisites exist in the starting stock. Verify output availability and submit via `finish_work_order`.

## Retrieved Lessons
- **dependency-w12-r02** (Form Core Output Production with Reused Prerequisites): Confirms `form_core` can be executed directly when no prior processing exists, though it typically requires `treat_core` as a prerequisite. This scenario assumes `treat_core` is not required here.
- **dependency-w12-r11** (Forming the Core Requires Pre-Treatment): Warns against assuming `treat_core` is already present in starting_stock. This skill explicitly avoids that assumption by targeting `form_core` directly.

## Execution Checklist
1. **Verify starting_stock**: Confirm no prior outputs exist (as stated in task instruction).
2. **Execute `form_core`**: Run the core-forming station to produce `output:form_core`.
3. **Confirm output availability**: Use `inspect` to validate `output:form_core` is present.
4. **Submit via `finish_work_order`**: End the work order once the target is achieved.

## Cautions
- Do not assume `treat_core` is already present in starting_stock when explicitly stated as unprocessed.
- Ensure `form_core` is the only processing step executed to avoid scrapping the workpiece.
- If `treat_core` becomes a hidden prerequisite, this workflow will fail; consider integrating `core-treatment-activation-validation` if errors occur.

Current observations and environment feedback always override this skill.