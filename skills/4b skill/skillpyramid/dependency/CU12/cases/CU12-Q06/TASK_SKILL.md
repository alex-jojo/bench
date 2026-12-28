# Install Export, Preview, and Print Components

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export, Preview, and Print components to meet the required outputs while managing work units and dependencies.

## Possible Strategies
1. **Inspect current state** to verify available outputs and remaining resources.
2. **Install missing components** in order: Export, Preview, Print.
3. **Confirm all required outputs** are ready before submission.

## Retrieved Lessons
- **Dependency management**: Install components in sequence to avoid missing prerequisites (dependency-cu12-cu12-r01).
- **Resource optimization**: Use work units efficiently to avoid voiding the image (dependency-cu12-cu12-r06).
- **Supplier-locked dependencies**: Follow tool-specific installation order when dependencies exist (dependency-cu12-cu12-r02).

## Execution Checklist
1. **Inspect** the current state to confirm available outputs and remaining resources.
2. **Install Export** using `install_export` to produce `export_ready`.
3. **Install Preview** using `install_preview` to produce `preview_ready`.
4. **Install Print** using `install_print` to produce `print_ready`.
5. **Submit** using `submit_installation` when all required outputs are ready.

## Cautions
- Avoid installing already ready components to prevent voiding the image.
- Monitor work units to ensure sufficient resources for all installations.
- If Print installation fails, verify that all prerequisites are met before retrying.
- Follow supplier-locked installation order when dependencies exist.

Current observations and environment feedback always override this skill.