---
name: dependency-cu06-cu06-r10
description: |
  Provisional Skill: PDF Installation Dependency Resolution via Sequential Chain
---

### Provisional Skill: PDF Installation Dependency Resolution via Sequential Chain  
**Supported Rules**:  
1. **Prerequisite Check**: PDF installation requires the sequential component dependency chain to be fully installed before attempting the PDF installation.  
2. **Order Sensitivity**: Installation order is enforced through the sequential chain; missing intermediate components (e.g., layout, text) will void the PDF installation.  
3. **Reuse Readiness**: Reuse existing outputs (e.g., `runtime_ready` from starting stock) through the sequential chain to avoid redundant steps.  

**Applicability**:  
- Valid for work orders requiring `pdf_ready` where `runtime_ready` is pre-installed.  
- Applicable when `install_pdf` fails due to unmet prerequisites, as observed in the trajectory.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact missing prerequisite for `pdf_ready` (e.g., `layout_ready`, `text_ready`, or `export_ready`) remains undetermined.  
- **Evidence Rules Out**: `runtime_ready` was already present, so it was not the missing component.  

**Observations**:  
- Installing `glyph_ready` and `font_ready` succeeded but did not satisfy `pdf_ready`'s dependencies.  
- The failed `install_pdf` attempt confirmed that prerequisites were unmet, ending the order.  

**Preserved Alternatives**:  
- The trajectory does not confirm whether `layout_ready` or other components were required, leaving room for alternative explanations.  
- Independent installations (e.g., `install_preview` or `install_raster`) might also influence dependency resolution but were not tested here.  

**Action Guidance**:  
Before attempting `install_pdf`, ensure the sequential component chain is complete.  
[reuse skill: sequential-component-installation | when: pdf_required | provides: pdf_ready]  
Inspect available_outputs to confirm all prerequisites (e.g., `layout_ready`, `text_ready`) are installed through the chain. Reorder steps if dependencies are missing.

**Verification**:  
Confirm `available_outputs` contains all installed components in the specified order before proceeding to `pdf_ready`.

**Constraints / Guardrails**:  
- Installing a component with missing prerequisites voids the image.  
- The sequential chain must be fully installed before `install_pdf` can succeed.  
- Reuse references ensure dependency chain integrity.  

**Output**:  
A fully installed dependency chain leading to `pdf_ready` for target-specific workflows.
