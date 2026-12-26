---
name: dependency-cu01-cu01-r02
description: |
  Skill: Export Installation Prerequisites with Runtime Dependency
---

### Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Export requires Layout and Text components** to be installed prior to installation. This is inferred from the failure to install Export after only Glyph and Raster were installed, despite runtime_ready being available.  
- **Missing prerequisites void the installation attempt** (confirmed by the "candidate_void" status and "missing_processing_prerequisite" reason).  

**Applicability:**  
- Applicable when the target output is `export_ready` and the available outputs include `runtime_ready` but lack `layout_ready` or `text_ready`.  
- Valid for work orders where dependencies are not explicitly listed in starting_stock.  

**Unresolved Cases:**  
- **Alternative dependency chains**: The failure could also stem from untested prerequisites (e.g., Font or Preview). This example does not confirm or deny such possibilities.  
- **Order of installation**: The trajectory reordered installations (Glyph → Raster → Export), but dependencies might require a specific sequence.  

**Evidence Rules Out:**  
- Installing Export without `layout_ready` or `text_ready` results in a voided candidate.  
- Reusing supplied outputs (e.g., `runtime_ready`) alone is insufficient for Export installation.  

**Preserved Alternatives:**  
- The failure might depend on additional components (e.g., `font_ready` or `pdf_ready`) not tested in this case.  
- The prerequisite could be a combination of components not explicitly identified here.  

**Note:** This rule is provisional and derived from a single trajectory. It does not establish universal constraints.

## Workflow
1. [reuse skill: runtime-installation-prerequisite | when: runtime_required | provides: runtime_ready]  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
3. Check if `layout_ready` and `text_ready` are available in `available_outputs`.  
4. If missing, the installation of `export_ready` will fail with "missing_processing_prerequisite".  
5. Proceed to install `export_ready` only if all prerequisites are met.  

## Constraints / Guardrails  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.
