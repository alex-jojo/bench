<trajectory_skill id="CU04-R04">


### Provisional Skill: Font Installation Dependency  
**Supported Rules:**  
- **Font Installation Prerequisite:** The `install_font` tool requires prior installation of `glyph_ready` and `runtime_ready` to succeed. This is inferred from the trajectory where `install_font` completed successfully after `install_glyph` and `runtime_ready` were available.  
- **Independent Installations:** Components like `text_ready` can be installed independently once prerequisites are met, as `install_text` succeeded without conflicts.  

**Applicability:**  
- Valid for work orders requiring `font_ready` where `glyph_ready` and `runtime_ready` are present in starting_stock or installed beforehand.  
- Applicable when the target output is explicitly `font_ready`, and other components (e.g., `text_ready`) are optional.  

**Unresolved Cases:**  
- **PDF Installation Failure:** The attempt to install `pdf_ready` failed due to a missing prerequisite, but the exact dependency (e.g., `layout_ready` or `raster_ready`) is untested. The evidence does not specify which component was missing, leaving alternative explanations (e.g., unmet dependencies, resource exhaustion).  
- **Work Unit Constraints:** The trajectory consumed 3 work units (initial 11 → 8 remaining), but the failure occurred after 4 steps. This does not establish a general rule about work unit thresholds for PDF installation.  

**Caveats:**  
- A single instance cannot confirm whether `pdf_ready` requires additional components beyond those listed.  
- The success of `install_font` does not guarantee it will always succeed in other contexts without verifying prerequisite availability.  

**Observations:**  
- `install_font` completed successfully after `install_glyph` and `runtime_ready` were installed.  
- `install_pdf` failed with a "missing_processing_prerequisite" error, but the specific missing component remains undetermined.
</trajectory_skill>

<trajectory_skill id="CU04-R07">


### Provisional Skill: Sequential Component Installation for Layout Readiness  
**Supported Rules**:  
1. **Component Dependencies**: Install `runtime`, `glyph`, `font`, `text`, and `layout` in sequence to achieve `layout_ready`. Each step builds on prior installations, with no explicit prerequisites defined in the context.  
2. **Resource Management**: Each installation consumes one work unit, reducing the remaining budget. The trajectory used 5 work units (initial 11 → final 6).  
3. **Submission Condition**: All required outputs (`layout_ready`) must be available before submitting. The trajectory confirmed this by submitting after `layout_ready` was added.  

**Applicability**:  
- Valid for work orders requiring `layout_ready` as the sole output.  
- Assumes no dependencies between components (e.g., `layout` does not require `export` or `preview`).  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out other installation sequences (e.g., `font` before `glyph`). The context allows reordering independent installations, so this trajectory’s sequence is one of multiple possibilities.  
- **Missing Prerequisites**: If a component requires another (e.g., `layout` depends on `text`), the observed sequence would fail. However, the trajectory’s success suggests such dependencies are not enforced here.  

**Evidence Rules Out**:  
- Installing `layout` before `text` or other components would void the image (per "installation with a missing prerequisite permanently voids the only image"). The trajectory avoided this by installing `layout` last.  

**Preserved Alternatives**:  
- Other component orders (e.g., `install_print` before `install_text`) might work if they align with hidden dependencies.  
- The trajectory’s success does not confirm or deny the necessity of intermediate steps like `install_export` or `install_preview`.
</trajectory_skill>

<trajectory_skill id="CU04-R11">


### Provisional Skill: Preview Installation Sequence  
**Supported Rules:**  
- To achieve `preview_ready`, install `runtime_ready`, `glyph_ready`, `screen_ready`, and `preview_ready` in sequence, followed by `submit_installation`.  
- Each installation step must be executed only once, as repeated installations void the image.  
- The required output (`preview_ready`) is finalized after installing all prerequisite components (observed in the trajectory).  

**Observations Establish:**  
- The trajectory successfully delivers `preview_ready` by installing `runtime`, `glyph`, `screen`, and `preview` in order, with no irreversible failures.  
- The submission is accepted, confirming the sequence meets the target.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not confirm whether `runtime`, `glyph`, or `screen` are prerequisites for `preview`. The observed sequence may reflect a valid dependency chain or coincidental order.  
- **Redundant Installations:** Installing non-`preview` components (e.g., `runtime`, `glyph`) may not be strictly necessary for `preview_ready`, but the trajectory includes them. Other sequences might achieve the goal with fewer steps.  
- **Work Unit Constraints:** The example uses 4 installation steps and 1 submission, costing 5 calls. Alternative paths with fewer steps (e.g., skipping non-essential components) could exist but are untested.  

**Untested Possibility:**  
- A direct installation of `preview_ready` without intermediate components might work, but the trajectory does not test this.  

**Evidence Rules Out:**  
- Installing `preview_ready` before `runtime`, `glyph`, or `screen` would void the image (per the "single-use" rule).  
- Reinstalling a component (e.g., `runtime`) after it is already ready would end the order.  

**Note:** This skill applies to the observed instance but cannot generalize to all cases. Alternative sequences or dependencies may exist.
</trajectory_skill>

<trajectory_skill id="CU04-R12">


### Skill: Preview Installation Prerequisites  
**Supported Rules**:  
- **Dependency Check**: Installing `preview_ready` requires all listed prerequisites (e.g., `layout_ready`, `text_ready`, or others) to be installed and available.  
- **Single-Use Constraint**: Installing a component with missing prerequisites voids the image, ending the order.  
- **Resource Management**: Each installation consumes work units; ensure sufficient units before attempting critical steps.  

**Applicability**:  
- This rule applies when the target output is `preview_ready` and the available outputs include components like `text_ready`, `font_ready`, or `glyph_ready` but not `preview_ready`.  
- It is relevant when the `install_preview` tool fails due to a `missing_processing_prerequisite` error.  

**Unresolved Cases**:  
- **Untested Possibility**: The exact prerequisite for `preview_ready` (e.g., `layout_ready`, `export_ready`, or another component) is not confirmed. The evidence only shows that `text_ready` and `runtime_ready` were present but insufficient.  
- **Alternative Explanation**: The failure could stem from a missing dependency not listed in the available outputs (e.g., a non-mentioned component or a version mismatch).  

**Observations**:  
- The trajectory shows `install_preview` failed after installing `text_ready`, `font_ready`, and `glyph_ready`, indicating these alone are insufficient.  
- The `runtime_ready` component (from starting stock) was present but did not resolve the prerequisite gap.  

**Action Guidance**:  
- Inspect available outputs (`inspect`) before installing `preview_ready` to confirm all required dependencies are met.  
- Avoid installing `preview_ready` without verifying its prerequisites, as this risks voiding the image.  

**Note**: This skill does not establish a universal rule for all cases. The failure in this instance may involve unobserved dependencies or system-specific constraints.
</trajectory_skill>

<trajectory_skill id="CU04-R14">


### Provisional Skill: Print Installation Prerequisites  
**Supported Rules**:  
- **Dependency Rule**: Installing `print_ready` requires the installation of `raster_ready` (untested possibility).  
- **Prerequisite Rule**: Missing components in the workflow (e.g., `raster_ready`) cause irreversible failure during `install_print`.  

**Observations**:  
- The trajectory failed at `install_print` with a `missing_processing_prerequisite` error.  
- Prior steps installed `screen_ready`, `text_ready`, `layout_ready`, and `preview_ready`, but `raster_ready` was not installed.  
- The starting stock included `font_ready`, `glyph_ready`, and `runtime_ready`, but `raster_ready` was absent.  

**Unresolved Cases**:  
- The failure could be due to an untested dependency (e.g., `raster_ready` required for `print_ready`).  
- Alternative explanations include missing dependencies not explicitly listed (e.g., `export_ready`, `pdf_ready`, or other components).  

**Key Distinction**:  
- **Untested Possibility**: `print_ready` requires `raster_ready` (not confirmed by evidence).  
- **Evidence Rules Out**: The failure was not caused by the absence of `font_ready`, `glyph_ready`, or `runtime_ready` (already present in starting stock).  

**Recommendation**: Future workflows must verify all dependencies for `print_ready` (e.g., `raster_ready`) before attempting installation.
</trajectory_skill>