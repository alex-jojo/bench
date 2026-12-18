# Preview Ready Installation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview component (preview_ready) and submit the completed workstation.

## Possible Strategies
1. Inspect available_outputs to confirm missing components.
2. Install the Preview component (preview_ready) if not already present.
3. Submit the work image once preview_ready is confirmed.

## Retrieved Lessons
- **linear-dependency-resolution-framework**: Install components in sequence, validate dependencies before installation.
- **dependency-cu02-cu02-r06**: Ensure all prerequisites for Preview installation are met to avoid failures.

## Execution Checklist
1. **Inspect**: Use `inspect` to check available_outputs and confirm preview_ready is missing.
2. **Install Preview**: Call `install_preview` to install the Preview component.
3. **Submit**: Use `submit_installation` to finalize the work order once preview_ready is in available_outputs.

## Cautions
- Ensure no missing prerequisites for Preview installation.
- Verify available_outputs before installation to avoid voiding the image.
- Monitor work units remaining to avoid exceeding the limit.