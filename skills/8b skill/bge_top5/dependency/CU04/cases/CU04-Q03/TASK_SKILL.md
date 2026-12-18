<trajectory_skill id="CU04-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness

**Supported Rules:**  
1. **Prerequisite Chain:** Install components in an order that progressively builds required dependencies (e.g., `runtime`, `glyph`, `font`, `text`, `layout`, `pdf`, then `export`). This sequence ensures all intermediate outputs are available for subsequent installations.  
2. **Independent Reordering:** While the example follows a specific order, the rules allow reordering independent installations. However, the trajectory suggests that installing `export` last is critical to avoid voiding the image.  
3. **Completion Threshold:** Submit only after all required outputs (e.g., `export_ready`) are explicitly produced.  

**Applicability:**  
- Valid for workflows requiring `export_ready` as the final output.  
- Assumes components like `runtime`, `glyph`, and `font` are prerequisites for higher-level components (e.g., `text`, `layout`, `pdf`).  

**Unresolved Cases:**  
- **Dependency Ambiguity:** The trajectory does not explicitly state dependencies between components (e.g., does `layout` require `text`?). Alternative explanations suggest some components may be functionally interdependent, but this is untested.  
- **Redundancy Risk:** Installing non-essential components (e.g., `pdf`) may not be strictly required for `export_ready`, but the example includes them. This could be a valid path or an artifact of the starting state.  

**Evidence Rules Out:**  
- Installing `export` before all prerequisites (e.g., `layout`, `pdf`) would void the image.  
- Submitting prematurely (before `export_ready`) would fail.  

**Alternative Explanations:**  
- The sequence might prioritize resource efficiency (e.g., using `work_units` optimally).  
- Some components (e.g., `raster`, `preview`) could be optional, but the example excludes them.  

**Key Takeaway:**  
The trajectory demonstrates that installing components in a logical sequence (starting with foundational ones like `runtime`) ensures success, but the exact order remains flexible as long as dependencies are met.
</trajectory_skill>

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

<trajectory_skill id="CU04-R13">


### Provisional Skill: Print Installation Sequence

**Supported Rules:**  
1. **Required Output Priority:** The `print_ready` component must be installed to satisfy the task's required output.  
2. **Independent Installations:** Components not directly dependent on `print_ready` (e.g., `font_ready`, `layout_ready`, etc.) can be installed in any order, as long as their prerequisites are met.  
3. **Prerequisite Check:** The `runtime_ready` component (already present in starting_stock) is a prerequisite for `print_ready`, ensuring compatibility.  

**Observations:**  
- The trajectory successfully installs `print_ready` as the final step, confirming its necessity for task completion.  
- Other components (e.g., `glyph_ready`, `text_ready`, `pdf_ready`) were installed sequentially but are not explicitly tied to `print_ready`'s dependency chain.  
- The order of non-critical components does not affect task success, aligning with the rule that independent installations may be reordered.  

**Unresolved Cases:**  
- **Alternative Dependencies:** It is untested whether `print_ready` requires specific other components (e.g., `layout_ready` or `text_ready`) to be installed first. The evidence does not confirm or deny this.  
- **Prerequisite Overlaps:** While `runtime_ready` is present, the trajectory does not explicitly verify if it is a strict prerequisite for `print_ready`, leaving room for alternative explanations.  

**Conclusion:**  
The trajectory demonstrates that installing `print_ready` is sufficient for task completion, but the exact dependency relationships for other components remain undetermined. The skill emphasizes the necessity of the required output while acknowledging the flexibility of non-critical installation sequences.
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