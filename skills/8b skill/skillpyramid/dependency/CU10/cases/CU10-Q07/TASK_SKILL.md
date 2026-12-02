# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export and Print components on a workstation with minimal work unit consumption while satisfying all prerequisite dependencies.

## Possible Strategies
1. Install required prerequisites for both Export and Print components
2. Install Export component (export_ready)
3. Install Print component (print_ready)
4. Submit completed installation

## Retrieved Lessons
- **Export Dependency Chain**: Export requires runtime, glyph, font, text, raster, and pdf components in sequence (dependency-cu10-cu10-r01)
- **Print Prerequisites**: Print requires runtime, glyph, font, text, and raster components (dependency-cu10-cu10-r13)
- **Prerequisite Validation**: Always verify available outputs before installation to avoid voiding the image (dependency-cu10-cu10-r18)

## Execution Checklist
- **Initial Inspection**: Use `inspect` to confirm no components are available
- **Install runtime_ready** (consumes 1 work unit)
- **Install glyph_ready** (consumes 1 work unit)
- **Install font_ready** (consumes 1 work unit)
- **Install text_ready** (consumes 1 work unit)
- **Install raster_ready** (consumes 1 work unit)
- **Install pdf_ready** (consumes 1 work unit)
- **Install export_ready** (consumes 1 work unit)
- **Install print_ready** (consumes 1 work unit)
- **Submit Installation**: Use `submit_installation` when both export_ready and print_ready are available

## Cautions
- Work unit conservation is critical (11 units available)
- Ensure all prerequisites are installed before attempting Print
- Submission requires both export_ready and print_ready to be available
- Installing with missing prerequisites voids the image
Current observations and environment feedback always override this skill.