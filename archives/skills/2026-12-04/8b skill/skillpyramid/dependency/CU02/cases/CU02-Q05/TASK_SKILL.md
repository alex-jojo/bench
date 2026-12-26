# Install Preview and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Preview and Print components when font/glyph/runtime are already available, ensuring all prerequisites are met before submission.

## Possible Strategies
1. Verify font_ready, glyph_ready, runtime_ready are available from starting_stock
2. Install missing components for preview_ready and print_ready in sequence
3. Submit installation when both target outputs are complete

## Retrieved Lessons
- **Prerequisite Awareness**: Use sequential installation to avoid voiding the image (from sequential-dependency-chain)
- **Independent Installations**: Font installation can be done standalone (from dependency-cu02-cu02-r03)
- **Preview Sequence**: Install text, layout, screen before preview (from dependency-cu02-cu02-r11)
- **Work Unit Management**: Monitor remaining work units (from common_instructions)

## Execution Checklist
1. **Initial Inspection**: Use `inspect` to confirm available_outputs contains font_ready, glyph_ready, runtime_ready
2. **Install Text**: Execute `install_text` if text_ready is not in available_outputs
3. **Install Layout**: Execute `install_layout` if layout_ready is not in available_outputs
4. **Install Screen**: Execute `install_screen` if screen_ready is not in available_outputs
5. **Install Preview**: Execute `install_preview` to produce preview_ready
6. **Install Print**: Execute `install_print` to produce print_ready
7. **Final Inspection**: Verify both preview_ready and print_ready are in available_outputs
8. **Submit Installation**: Execute `submit_installation` when both required outputs are complete

## Cautions
- **Work Unit Limits**: Ensure at least 2 work units remain for submission (initial 11 units - 5 installations = 6 remaining)
- **Dependency Order**: Installing components out of sequence may void the image
- **No Duplicates**: Avoid reinstalling components already in available_outputs
- **Submission Only When Ready**: Submit only when both preview_ready and print_ready are confirmed