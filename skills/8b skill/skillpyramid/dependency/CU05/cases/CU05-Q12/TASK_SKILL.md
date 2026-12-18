# Preview and Print Submission Skill

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Submit the work order when Preview and Print components are already pre-installed in the starting stock, avoiding unnecessary installations.

## Possible Strategies
1. Verify `preview_ready` and `print_ready` are present in `starting_stock` 
2. Execute submission immediately since no installation is required

## Retrieved Lessons
- **dependency-cu05-cu05-r15**: Base component status inference from starting_stock confirms `preview_ready` and `print_ready` are available
- **core-component-installation**: Prerequisite validation confirms no missing components need installation
- **dependency-cu05-cu05-r13**: Print readiness is already satisfied in starting_stock

## Execution Checklist
- [ ] Inspect available_outputs to confirm `preview_ready` and `print_ready` are present (starting_stock includes these)
- [ ] Submit installation using `submit_installation` tool

## Cautions
- Starting_stock explicitly includes `preview_ready` and `print_ready` - no installation attempts needed
- Submission must occur exactly once after validation to avoid image voidance
- No work units are consumed by this submission

Current observations and environment feedback always override this skill.