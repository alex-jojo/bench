# Preview and Print Submission Verification

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Verify workstation readiness for delivery when Preview and Print outputs are already present in starting_stock

## Possible Strategies
Confirm required outputs are present in starting_stock through inspection, then execute submission when both are explicitly confirmed in available_outputs

## Retrieved Lessons
- component-installation-dependency-management: submission-only-on-complete logic confirms that submission must occur only when required outputs are explicitly confirmed
- dependency-cu11-cu11-r20: validation of workstation readiness for delivery shows that no additional installations are needed when required outputs are already present
- component-installation-prerequisite-management: verification of starting_stock contents confirms that no installations should be attempted on components already present

## Execution Checklist
1. Use inspect to confirm preview_ready and print_ready are present in available_outputs
2. Verify no other installations are needed since both required outputs are already in starting_stock
3. Execute submit_installation when both required outputs are explicitly confirmed

## Cautions
- Do not attempt to install preview_ready or print_ready since they are already present in starting_stock (this would void the image)
- Ensure submission only occurs when both required outputs are explicitly confirmed in available_outputs
- Do not assume components are ready if not listed in starting_stock
- Avoid installing any components that are already present in starting_stock

Current observations and environment feedback always override this skill.