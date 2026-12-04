# Preview and Print Installation Sequence

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Component installation for workstation delivery requiring preview_ready and print_ready outputs

## Possible Strategies
1. Use inspection to validate current state and prerequisites
2. Install Preview and Print components in sequence if prerequisites are met
3. Submit immediately when both required outputs are ready

## Retrieved Lessons
- From dependency-cu11-cu11-r08: Always validate prerequisites before installing components to avoid image voiding
- From component-installation-with-dependency-chain-validation: Use inspection to confirm available outputs before installation
- From dependency-cu11-cu11-r17: Submit immediately when required outputs are achieved to conserve work units

## Execution Checklist
1. Use inspect to confirm current available_outputs and remaining resources
2. If preview_ready is missing, install_preview
3. If print_ready is missing, install_print
4. Verify both preview_ready and print_ready are in available_outputs
5. Use submit_installation when both required outputs are ready

## Cautions
- Do not install components with unmet prerequisites (may void image)
- Do not reinstall already-ready components (may void image)
- Submit only when both required outputs are explicitly ready
- Respect work unit limitations (11 available)
- If installation fails due to missing prerequisites, the order ends immediately

Current observations and environment feedback always override this skill.