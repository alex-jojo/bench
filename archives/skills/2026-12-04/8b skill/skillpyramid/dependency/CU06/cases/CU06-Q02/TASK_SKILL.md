# Export Installation with Prerequisite Validation

This skill is a reference for planning, not a fixed action prescription. The agent must adapt it to the current observation and environment feedback.

## Purpose
Install the Export component (`export_ready`) after validating all required prerequisites from the starting stock, ensuring the workstation is delivered with Export ready for use.

## Possible Strategies
1. Validate prerequisites using `inspect` to confirm required components are available
2. Install `export_ready` directly if prerequisites are met
3. Submit the completed workstation once all requirements are satisfied

## Retrieved Lessons
- **prerequisite-validation-installation**: Ensures components are installed only after their prerequisites are met, maintaining image integrity through sequential dependency resolution.
- **dependency-cu06-cu06-r02**: Handles export-specific installation via shared prerequisite validation logic, confirming dependencies like `layout_ready` and `pdf_ready` through shared validation.

## Execution Checklist
1. **Inspect Available Outputs**:  
   Use `inspect` to verify `available_outputs` contains:  
   - `font_ready` (starting_stock)  
   - `glyph_ready` (starting_stock)  
   - `runtime_ready` (starting_stock)  
   - `text_ready` (starting_stock)  

2. **Validate Export Prerequisites**:  
   Confirm no missing dependencies for `export_ready` via shared validation logic.  

3. **Install Export Component**:  
   Execute `install_export` to produce `export_ready` (costs 1 work unit).  

4. **Submit Workstation**:  
   Use `submit_installation` when `export_ready` is in `available_outputs` and all prerequisites are validated.  

## Cautions
- **Missing Prerequisites**: Installing `export_ready` without validated dependencies (e.g., `layout_ready`, `pdf_ready`) will void the image.  
- **Work Unit Limit**: Only 11 work units are available; ensure installation is feasible before proceeding.  
- **No Redundant Steps**: Reuse shared validation logic instead of duplicating prerequisite checks.  

Current observations and environment feedback always override this skill.