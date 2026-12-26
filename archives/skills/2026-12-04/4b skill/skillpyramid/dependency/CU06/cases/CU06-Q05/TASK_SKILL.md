# install_preview_print_with_prerequisites

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Preview and Print components in the correct order, ensuring all prerequisites are met to avoid voiding the image.

## Possible Strategies
1. Inspect the current state to identify missing components.
2. Install text, layout, and pdf in sequence to satisfy dependencies.
3. Install Preview and Print after all prerequisites are complete.

## Retrieved Lessons
- **prerequisite-installation-sequence**: Ensure components (text, layout, pdf) are installed in order.
- **dependency-cu06-cu06-r14**: Print requires layout_ready to be installed first.

## Execution Checklist
1. **Inspect** the available outputs to confirm missing components (text, layout, pdf).
2. **Install text** if not already ready (produces text_ready).
3. **Install layout** after text is ready (produces layout_ready).
4. **Install pdf** after layout is ready (produces pdf_ready).
5. **Install Preview** (produces preview_ready).
6. **Install Print** (produces print_ready).
7. **Submit** the installation when both preview_ready and print_ready are confirmed.

## Cautions
- Do not attempt to install Preview or Print without completing the prerequisite sequence (text, layout, pdf).
- Single-use installations: Reinstalling already ready components voids the image.
- If any prerequisite is missing, the installation of Preview or Print will fail, ending the order.

Current observations and environment feedback always override this skill.