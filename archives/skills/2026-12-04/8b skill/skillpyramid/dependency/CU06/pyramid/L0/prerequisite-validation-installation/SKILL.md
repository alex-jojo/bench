---
name: prerequisite-validation-installation
description: |
  Validates component prerequisites and enforces sequential installation to avoid voiding the image
---

### Prerequisite Validation and Sequential Installation

**Purpose**  
Ensures components are installed only after their prerequisites are met, maintaining image integrity through sequential dependency resolution.

**When to Use**  
Before installing any component requiring prerequisites (e.g., `pdf_ready` needing `layout_ready`). Applies to all supplier-locked components with dependency chains.

**Inputs / Expected Context**  
- `available_outputs` containing pre-installed components  
- `starting_stock` with initial components  
- `work_units` remaining for installation steps  

**Workflow**  
1. **Inspect Prerequisites**: Use `inspect` to verify all required components (e.g., `layout_ready` for `pdf_ready`) are in `available_outputs`.  
2. **Sequential Installation**: Install components in dependency-validated order (e.g., `runtime → glyph → font → text → layout → pdf`).  
3. **Work Unit Management**: Track remaining work units; each installation consumes one unit.  
4. **Submission**: Only submit when all target outputs (e.g., `pdf_ready`) are in `available_outputs` and no prerequisites are missing.  

**Verification**  
- Confirm `available_outputs` includes all required components before installation.  
- Validate submission occurs only after all dependencies are satisfied.  

**Constraints / Guardrails**  
- Installing a component with missing prerequisites voids the image.  
- Reordering independent installations is allowed only if dependencies are satisfied.  
- Work units are consumed per installation; insufficient units prevent further steps.  

**Output**  
- `available_outputs` with installed components (e.g., `pdf_ready`)  
- Validated dependency chain ensuring no irreversible failures

[reuse skill: prerequisite-validation-installation | when: dependency validation required | provides: prerequisite validation and sequential installation]
