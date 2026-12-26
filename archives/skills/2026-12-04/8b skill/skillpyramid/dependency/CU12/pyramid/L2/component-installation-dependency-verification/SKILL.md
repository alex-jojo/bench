---
name: component-installation-dependency-verification
description: |
  Abstract skill for installing a target component while validating prerequisites, avoiding irreversible failures, and ensuring submission only when required outputs are fully available
---

### Component Installation with Dependency Verification

**Purpose**  
Installs a target component while validating prerequisites, avoiding irreversible failures, and ensuring submission only when required outputs are fully available.

**When to Use**  
When installing a specific component (e.g., export, font, glyph) that requires prerequisite validation and dependency checks before proceeding.

**Inputs / Expected Context**  
- Target component to install (e.g., `install_export`, `install_font`)  
- Available outputs from `available_outputs` and `starting_stock`  
- Work units for installation steps  
- Required outputs for submission  

**Workflow**  
1. **Prerequisite Check**: Verify all required components for the target installation are installed (e.g., `layout_ready`, `text_ready`).  
2. **Install Target Component**: Execute the installation tool (e.g., `install_export`) to produce the required output (e.g., `export_ready`).  
3. **Dependency Validation**: Ensure no missing prerequisites void the image; if a prerequisite is missing, the installation fails irreversibly.  
4. **Submission**: Only call `submit_installation` when all requested outputs (e.g., `export_ready`) are explicitly in `available_outputs`.  

**Verification**  
- Confirm the target component’s output (e.g., `export_ready`) is in `available_outputs` after installation.  
- Validate that no irreversible failures occurred due to missing prerequisites.  
- Ensure submission is called only when all required outputs are present.  

**Constraints / Guardrails**  
- **Dependency Checks**: Missing prerequisites void the image and end the order.  
- **Irreversible Failures**: Installing a component with missing prerequisites or redundant steps voids the image.  
- **Submission Conditions**: Submission is only valid when all required outputs are explicitly available.  

**Output**  
The target component’s output (e.g., `export_ready`, `font_ready`) and a valid `available_outputs` list for submission.
