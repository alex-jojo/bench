# Install Preview for Preview Readiness

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component to produce preview_ready output when all required prerequisites are already available in starting_stock.

## Possible Strategies
1. Confirm screen_ready is available (required prerequisite for preview)
2. Install Preview component using install_preview tool
3. Submit installation when preview_ready is confirmed

## Retrieved Lessons
- **Sequential Dependency Chain**: Prerequisites must be confirmed before installation (from sequential-dependency-chain)
- **Preview Readiness Sequence**: Requires installing screen before preview (from dependency-cu02-cu02-r11)
- **Single-Use Constraint**: Installing an already-ready component voids the image (from common_instructions)

## Execution Checklist
- **Check Prerequisites**: Use `inspect` to verify screen_ready is in available_outputs
- **Install Preview**: If screen_ready is missing, install_screen first (consumes 1 work unit)
- **Install Preview Component**: Execute install_preview (consumes 1 work unit)
- **Submit Installation**: Call submit_installation when preview_ready is confirmed

## Cautions
- Ensure screen_ready is available before installing preview (prerequisite not in starting_stock)
- No work units will be left after installation (11 → 9)
- Submission only valid when preview_ready is in available_outputs
- Do not install unnecessary components like export or font

Current observations and environment feedback always override this skill.