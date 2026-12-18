# Install Export and Print Workstation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install Export and Print components for a workstation with minimal calls while ensuring all prerequisite components are installed to avoid voiding the image.

## Possible Strategies
1. Inspect the initial state to confirm no components are ready
2. Install core components (runtime, glyph, font, text) to satisfy prerequisites for Print
3. Install raster to enable image processing required for Print
4. Install Print component (print_ready)
5. Install Export component (export_ready)
6. Submit the workstation when both target outputs are ready

## Retrieved Lessons
- **dependency-cu05-cu05-r13**: Requires core components (runtime, glyph, font, text) and raster before installing Print
- **core-component-installation**: Establishes required installation order for foundational components
- **base-component-installation**: Provides standardized sequence for prerequisite satisfaction

## Execution Checklist
1. **Inspect** the current state to confirm no components are ready
2. **Install runtime** to establish base system compatibility
3. **Install glyph** to provide foundational text rendering
4. **Install font** to enable scalable text formatting
5. **Install text** to complete core content processing
6. **Install raster** to enable image processing for Print
7. **Install print** to finalize print-ready output
8. **Install export** to achieve export-ready output
9. **Submit_installation** when both export_ready and print_ready are in available_outputs

## Cautions
- Do not install Export or Print without required prerequisites (runtime, glyph, font, text, raster)
- Each installation consumes 1 work unit (total 6 units used)
- Ensure all components are installed in the correct sequence to avoid image voidance
- Submit only when both target outputs are confirmed in available_outputs
Current observations and environment feedback always override this skill.