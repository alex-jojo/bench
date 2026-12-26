# Export, Preview, and Print Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation when Export is already present in the starting_stock, ensuring all required outputs (export_ready, preview_ready, print_ready) are ready for submission.

## Possible Strategies
1. Use prerequisite validation to confirm no missing dependencies for Preview and Print
2. Install only the missing components (Preview and Print) since Export is already present
3. Submit when all three required outputs are explicitly ready in available_outputs

## Retrieved Lessons
- **prerequisite-validation-sequential-dependency-management**: Validate component prerequisites to avoid image voiding by inspecting current state and verifying dependencies before installation
- **print-installation-prerequisite-check**: Verify dependencies for Print installation using standardized prerequisite validation
- **component-installation-prerequisite-management**: Manage sequential dependencies by reusing existing outputs and avoiding redundant installations

## Execution Checklist
1. **Inspect** the current available_outputs and resources to confirm:
   - export_ready is already present (from starting_stock)
   - preview_ready and print_ready are missing
   - No unmet dependencies exist for Preview and Print installation
2. **Install Preview** using `install_preview` if prerequisites are met
3. **Install Print** using `install_print` if prerequisites are met
4. **Submit** when all three required outputs (export_ready, preview_ready, print_ready) are explicitly listed in available_outputs

## Cautions
- Do not reinstall Export as it's already present in starting_stock
- Installing components with missing prerequisites will void the image (use inspect first)
- Each installation consumes 1 work unit and 1 call (current resources: 11 work units, 13 remaining calls)
- Submit only when all three required outputs are explicitly ready in available_outputs

Current observations and environment feedback always override this skill.