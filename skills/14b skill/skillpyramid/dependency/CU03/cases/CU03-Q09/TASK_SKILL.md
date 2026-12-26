# Export, Preview, and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation sequence for delivering a workstation with Export, Preview, and Print ready when Export is pre-installed and Preview/Print are missing

## Possible Strategies
1. Verify Export is already present in starting_stock
2. Check for missing Preview and Print components
3. Install Preview and Print in dependency-ordered sequence
4. Submit when all three required outputs are ready

## Retrieved Lessons
- From *sequential-component-installation-with-runtime-prerequisites*: Verify dependencies before installation to avoid image voiding
- From *component-installation-prerequisite-sequence*: Install components in logical order based on dependencies
- From *dependency-cu03-cu03-r14*: Only install components explicitly required for the target output

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready is already present
2. **Check** if preview_ready and print_ready are missing from available_outputs
3. **Install Preview** using install_preview if not already ready
4. **Install Print** using install_print if not already ready
5. **Submit** using submit_installation only when all three required outputs (export_ready, preview_ready, print_ready) are explicitly ready in available_outputs

## Cautions
- Installing components with missing prerequisites will void the image
- Must verify component readiness before installation to avoid wasted work units
- Submission should only occur when all required outputs are explicitly ready
- Do not install components unrelated to the target output (e.g., PDF, Font) as they may introduce untested dependencies

Current observations and environment feedback always override this skill.