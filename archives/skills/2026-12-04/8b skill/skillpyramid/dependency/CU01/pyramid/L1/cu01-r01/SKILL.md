---
name: dependency-cu01-cu01-r01
description: |
  Skill: Sequential Component Installation for Export Readiness
---

### Skill: Sequential Component Installation for Export Readiness  
**Supported Rules**:  
1. **Dependency Order**: Install components in the sequence `runtime → glyph → font → text → layout → pdf → export` to ensure all prerequisites for `export_ready` are met. This order aligns with the trajectory’s success, where each step added a new output without voiding the image.  
2. **Prerequisite Validation**: Install only missing components; avoid redundant installations (e.g., `export` is installed last after all dependent components).  
3. **Submission Condition**: Submit only when `export_ready` and all required outputs are available, confirmed by `available_outputs` listing `export_ready`.  

**Applicability**:  
- Valid for work orders requiring `export_ready` as the final output.  
- Assumes no conflicting dependencies (e.g., `export` may implicitly depend on `pdf`, `layout`, or `text` as shown in the trajectory).  

**Unresolved Cases**:  
- **Alternative Sequences**: The evidence does not rule out other valid orders (e.g., installing `layout` before `pdf` if dependencies allow).  
- **Prerequisite Overlaps**: The trajectory does not clarify if `runtime` or `glyph` are strictly required for `export`, though their installation succeeded without voiding the image.  

**Observations**:  
- The trajectory’s success confirms that the sequence installs components without voiding the image, but does not validate if deviations (e.g., skipping `font`) would fail.  
- `submit_installation` is valid only after `export_ready` is in `available_outputs`, as seen in step 8.  

**Note**: This skill is provisional and applies to the observed case. Other workflows may exist depending on hidden dependencies or resource constraints.

[reuse skill: runtime-installation-prerequisite | when: installing runtime prerequisite | provides: runtime_ready]

## Workflow  
1. Reuse `runtime-installation-prerequisite` to ensure `runtime_ready` is available.  
2. Verify `runtime_ready` is in `available_outputs` via `inspect`.  
3. Proceed to install subsequent components (e.g., `glyph`, `font`, etc.) after confirming `runtime_ready` is available.  

## Verification  
- Confirm `runtime_ready` is listed in `available_outputs` after reuse.  
- Ensure no irreversible failures (e.g., `candidate_void`) occur during installation.  

## Constraints / Guardrails  
- Single-use installation: Installing `runtime` again after `runtime_ready` is already present voids the image.  
- Mandatory prerequisite: Failure to install `runtime_ready` before dependent components results in voided candidates.  
- No resource constraints: This step consumes 1 work unit.  

## Output  
- `runtime_ready`: Confirmed availability in `available_outputs` after successful reuse.  
- `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, `pdf_ready`, `export_ready`: Sequentially produced as prerequisites are met.
