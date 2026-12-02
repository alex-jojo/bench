# Install Print for Required Output

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Print component to achieve the required output `print_ready`, ensuring no unnecessary installations and adherence to single-use constraints.

## Possible Strategies
- Directly install `print_ready` if not already available, as no prerequisites are specified in the starting stock.
- Verify available outputs before installation to avoid voiding the image.

## Retrieved Lessons
- **sequential-component-installation-pattern**: Apply direct installation logic for `print_ready` when no dependencies are inferred.
- **dependency-cu04-cu04-r11**: Confirm that `print_ready` does not require prior installations beyond what is explicitly stated.

## Execution Checklist
1. **Inspect Current State**: Use `inspect` to confirm `print_ready` is not already available.
2. **Install Print**: Execute `install_print` to produce `print_ready`.
3. **Submit**: Use `submit_installation` once `print_ready` is confirmed in `available_outputs`.

## Cautions
- **Single-Use Installation**: Avoid reinstalling `print_ready` if it is already ready, as this voids the image.
- **Prerequisite Check**: Ensure no missing prerequisites for `print_ready` are present. If dependencies exist, they must be installed first.
- **Work Unit Management**: Monitor remaining work units to avoid exceeding limits during installation.

Current observations and environment feedback always override this skill.