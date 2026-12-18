# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components on the workstation, ensuring all prerequisites are met and required outputs are ready for submission.

## Possible Strategies
Install required components in prerequisite order, verify availability, then submit completed workstation.

## Retrieved Lessons
- **Print requires Preview and Runtime**: Print installation requires Preview (dependency-cu10-cu10-r14), which requires Runtime (already available in starting stock).
- **Runtime reuse patterns**: Use the install-runtime skill to validate Runtime readiness (dependency-cu10-cu10-r15).
- **Base component installation**: Follow the install-runtime pattern for prerequisite validation (install-runtime).

## Execution Checklist
1. **Verify prerequisites**: Confirm runtime_ready is available (already in starting stock).
2. **Install Preview**: Call `install_preview` to produce `preview_ready` (required for Print).
3. **Install Print**: Call `install_print` to produce `print_ready` (required output).
4. **Install Export**: Call `install_export` to produce `export_ready` (required output).
5. **Confirm outputs**: Ensure both `export_ready` and `print_ready` are in `available_outputs`.
6. **Submit installation**: Call `submit_installation` when all required outputs are ready.

## Cautions
- **Prerequisite validation**: Installing Print without Preview or Export without Runtime will void the image.
- **Resource limits**: 11 work units are available; each installation consumes 1 unit.
- **Submission requirement**: Submit only when both `export_ready` and `print_ready` are confirmed in `available_outputs`.

Current observations and environment feedback always override this skill.