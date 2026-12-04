# Export Installation and Submission

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (export_ready) on a workstation where it is not already present, and submit the work order immediately after achieving the required output.

## Possible Strategies
1. Verify if export_ready is already present in available_outputs.
2. If missing, install_export to produce export_ready.
3. Submit immediately after export_ready is confirmed in available_outputs.

## Retrieved Lessons
- From *sequential-prerequisite-fulfillment-and-immediate-submission-for-component-installation*: Ensure no unmet prerequisites are installed, and submit immediately after achieving the required output.
- From *dependency-cu06-cu06-r20*: Manage resource constraints by minimizing calls and reusing existing components.

## Execution Checklist
1. **Inspect** the current state to confirm whether export_ready is already present in available_outputs.
2. If export_ready is missing:
   - Use **install_export** to install the Export component.
   - Confirm export_ready is now in available_outputs.
3. Use **submit_installation** to submit the work order once export_ready is confirmed.

## Cautions
- Do not install Export if prerequisites are unmet (not explicitly listed here).
- Ensure submission occurs only after export_ready is confirmed in available_outputs.
- Minimize calls by reusing existing components and avoiding unnecessary installations.

Current observations and environment feedback always override this skill.