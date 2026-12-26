# Export Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstations requiring export_ready output

## Possible Strategies
Verify export_ready status via inspection, install if missing using install_export, then submit_installation once ready. Leverage existing runtime_ready from starting_stock to avoid redundant work.

## Retrieved Lessons
- From "sequential-component-installation-pattern": Prioritize verification of component readiness before installation, and reuse existing outputs to minimize resource expenditure
- From "dependency-cu09-cu09-r08": Submit immediately after required output is confirmed to avoid unnecessary work-unit expenditure
- From "dependency-cu09-cu09-r16": Understand component readiness states through inspection before attempting installation

## Execution Checklist
1. **Inspect** available_outputs to confirm export_ready status
2. If export_ready is missing:
   - Verify work_units ≥ 1 (current: 11)
   - Execute install_export (consumes 1 work unit, 1 call)
3. Once export_ready appears in available_outputs:
   - Execute submit_installation (0 work units, 1 call)
4. Confirm submission success through environment feedback

## Cautions
- Avoid installing Export if already present (voids image)
- Ensure work_units ≥1 before installation attempt
- Verify no conflicting installations in starting_stock
- Submit only when export_ready is explicitly confirmed in available_outputs
- Do not install extraneous components beyond what's required for export_ready

Current observations and environment feedback always override this skill.