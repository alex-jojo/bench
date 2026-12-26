# Install Preview for Preview Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to achieve `preview_ready` output when all dependencies are met in the starting_stock.

## Possible Strategies
1. Verify `runtime_ready` is available (already in starting_stock)
2. Install `preview_ready` using `install_preview` tool
3. Submit installation when `preview_ready` is confirmed

## Retrieved Lessons
- **Prerequisite Validation**: Use `install-runtime` to ensure runtime readiness (already satisfied in starting_stock)
- **Component Installation**: Install `preview_ready` directly as no additional dependencies are required beyond those in starting_stock
- **Submission Protocol**: Submit only when `preview_ready` is explicitly produced

## Execution Checklist
- [ ] Confirm `runtime_ready` is in available_outputs (from starting_stock)
- [ ] Execute `install_preview` to produce `preview_ready`
- [ ] Verify `preview_ready` appears in available_outputs
- [ ] Submit installation using `submit_installation`

## Cautions
- Assumes no hidden dependencies beyond explicitly listed starting_stock components
- Verify available_outputs before submission to avoid missing prerequisites
- Work units (11) and calls (13) are sufficient for this single installation and submission

Current observations and environment feedback always override this skill.