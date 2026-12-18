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

<trajectory_skill id="CU04-R08">


### Provisional Skill: Layout Installation Dependency Chain and Export Prerequisite Failure  

**Supported Rules:**  
1. **Component Installation Order:** Install components in a sequence that builds prerequisites incrementally (e.g., `glyph`, `font`, `text`, `layout`) to avoid voiding the image.  
2. **Independent Installations:** Components like `screen` or `export` can be installed independently if their prerequisites are met, but their installation may depend on unseen constraints.  
3. **Prerequisite Enforcement:** Installing `export` requires an unobserved prerequisite (not listed in `available_outputs` or `starting_stock`), which was missing in this case.  

**Observations:**  
- The trajectory successfully installed `layout_ready` (step 4) by reusing `runtime_ready` from `starting_stock` and sequentially installing `glyph`, `font`, and `text`.  
- `export_ready` failed at step 6 due to a **missing_processing_prerequisite**, indicating an unmet requirement not explicitly documented in the tool descriptions.  

**Unresolved Cases:**  
- The exact prerequisite for `export` remains unidentified (e.g., a missing component like `raster` or `preview`).  
- The failure does not invalidate earlier steps, as the image was not permanently voided until the final attempt.  

**Alternative Explanations:**  
- The prerequisite might be a hidden dependency (e.g., a system-level resource or a component not listed in the toolset).  
- The failure could stem from a work unit exhaustion (only 5 units remained), though the error explicitly cites a prerequisite issue.  

**Applicability:**  
This skill applies to workflows requiring `layout_ready` but warns against assuming `export` can be installed without verifying unlisted prerequisites.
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