# Export, Preview, and Print Installation Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components on a workstation where Export is already pre-installed, following dependency rules to avoid image voiding

## Possible Strategies
1. Use inspection to confirm current component status
2. Install only missing components (Preview and Print)
3. Verify no hidden prerequisites for new installations
4. Submit when all three required outputs are ready

## Retrieved Lessons
- From component-installation-prerequisite-chain-pattern: Always check starting_stock to avoid redundant installations and validate dependencies through inspection
- From dependency-cu12-cu12-r01: Understand that Export may depend on prior components (like layout or pdf), but since Export is already ready, those dependencies are already satisfied
- From component-installation-prerequisite-chain-management: Follow ordered installation when dependencies exist, but only install what's needed for the target output

## Execution Checklist
1. **Inspect** available_outputs to confirm current component status
   - Verify export_ready is already present (from starting_stock)
   - Check if preview_ready and print_ready are missing
2. **Install Preview** component using `install_preview` if not already ready
   - Ensure no missing prerequisites (use inspect if uncertain)
3. **Install Print** component using `install_print` if not already ready
   - Ensure no missing prerequisites (use inspect if uncertain)
4. **Submit** using `submit_installation` when all three required outputs (export_ready, preview_ready, print_ready) are explicitly ready in available_outputs

## Cautions
- Do not reinstall Export as it's already in starting_stock
- Verify no hidden prerequisites for Preview/Print installation through inspection
- Submit only when all three required outputs are explicitly ready (check available_outputs)
- Each installation consumes 1 work unit (total 2 units needed for this task)
- Avoid parallel installations if dependencies require strict ordering

Current observations and environment feedback always override this skill.