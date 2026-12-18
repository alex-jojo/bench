<trajectory_skill id="CU12-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
1. **Dependency Chain:** To achieve `export_ready`, install components in the sequence: `runtime_ready` → `glyph_ready` → `font_ready` → `layout_ready` → `pdf_ready` → `export_ready`. This order was successful in the observed trajectory.  
2. **Prerequisite Reuse:** Reuse outputs from earlier installations (e.g., `runtime_ready` enables subsequent steps).  
3. **Independent Reordering:** While the observed trajectory follows a specific sequence, the problem allows reordering independent installations. However, this instance’s success relied on the above sequence.  

**Observations:**  
- The trajectory installed `export_ready` last, after five preceding components.  
- Each step added a new output to `available_outputs`, confirming no missing prerequisites during installation.  
- Submission succeeded only after all required outputs (including `export_ready`) were present.  

**Unresolved Cases:**  
- **Alternative Dependencies:** The evidence does not confirm if other component orders (e.g., installing `export_ready` before `pdf_ready`) would fail or succeed.  
- **Implicit Dependencies:** The rules do not explicitly state dependencies between components, so the observed sequence may not apply universally.  

**Caveats:**  
- This trajectory’s success does not prove the sequence is always required.  
- Other valid paths might exist, but this instance’s constraints (e.g., starting with no components) may limit options.  

**Action Guidance:**  
Install components in the observed sequence to ensure `export_ready` is achievable, but verify prerequisites before reordering. Use `inspect` to confirm `available_outputs` before each step.
</trajectory_skill>

<trajectory_skill id="CU12-R02">


### Skill: Export Installation Prerequisite Verification  
**Supported Rules**:  
- **Install Export Only After Prerequisites Are Met**: The trajectory demonstrates that attempting to install `export_ready` without fulfilling its prerequisites results in a failure (`missing_processing_prerequisite`). This rules out the possibility of installing Export independently of other components.  
- **Reuse Supplied Outputs**: The starting stock includes `runtime_ready`, which may be a prerequisite for Export, but its sufficiency is untested. Independent installations (e.g., `font_ready`, `glyph_ready`) do not substitute for required dependencies.  

**Unresolved Cases**:  
- **Unknown Prerequisites for Export**: The trajectory does not specify which components are prerequisites for `install_export`. While `runtime_ready` is present, it may not be sufficient. This leaves open the possibility that other components (e.g., `layout_ready`, `text_ready`, or `pdf_ready`) are required but untested.  
- **Order of Installation**: The failure occurred after installing `font_ready` and `glyph_ready`, but the sequence of operations (e.g., installing `layout` or `text` first) could affect success.  

**Observations**:  
- The `install_export` step failed due to a prerequisite missing, confirming that standalone installation of Export is invalid.  
- The presence of `runtime_ready` in starting stock does not guarantee Export compatibility, as the failure suggests additional dependencies.  

**Preserved Alternatives**:  
- Export might require a combination of components (e.g., `layout_ready` and `text_ready`) not installed in this case.  
- The prerequisite could be a hidden dependency (e.g., a system-level requirement not listed in tools).  

**Applicability**: This skill applies to any instance where `install_export` is attempted, emphasizing the need to verify prerequisites before installation.
</trajectory_skill>

<trajectory_skill id="CU12-R09">


### Provisional Skill: PDF Installation as Final Required Output  
**Supported Rules:**  
1. **Install PDF Component:** The `install_pdf` tool must be executed to produce `pdf_ready`, which is the explicitly required output. This is confirmed by the trajectory's final step (Step 5) and successful submission (Step 6).  
2. **Independent Installations May Be Reordered:** The trajectory installs non-PDF components (`runtime`, `glyph`, `font`, `layout`) before `pdf_ready`, but the common instructions permit reordering independent installations. No dependency between these components and `pdf_ready` is explicitly established.  

**Observations:**  
- The `pdf_ready` output is added in Step 5, and submission succeeds in Step 6, confirming it as the critical deliverable.  
- Other components (e.g., `runtime`, `font`) are installed but not required for the final outcome, suggesting they are optional or prerequisites for other workflows not tied to this task.  

**Unresolved Cases:**  
- **Dependency Uncertainty:** The trajectory does not confirm whether `pdf_ready` depends on prior components (e.g., `layout`, `font`). While the installation order is valid under the "independent installations" rule, dependencies could exist in other scenarios.  
- **Alternative Paths:** Installing `pdf_ready` directly without intermediate components might also succeed, but this is untested in this instance.  

**Evidence Rules Out:**  
- Installing `pdf_ready` without prior components is not invalid here, as the trajectory’s success demonstrates that intermediate steps are optional.  
- No irreversible failures occurred, so the sequence of installations is valid under the given rules.  

**Applicability:**  
This skill applies to work orders requiring `pdf_ready` as the sole deliverable, where other components are either optional or part of unrelated workflows. Reordering installations is permissible, but dependencies must be validated in new contexts.
</trajectory_skill>

<trajectory_skill id="CU12-R12">


### Provisional Skill: Preview Installation Prerequisites  
**Supported Rules:**  
- **Preview requires specific prerequisites** (e.g., Layout, Text, or other components) to be installed before it can be successfully applied.  
- **Missing prerequisites void the installation** (e.g., attempting to install `preview_ready` without required components results in a `candidate_void` failure).  
- **Independent installations may be reordered**, but dependencies must be resolved before final submission.  

**Applicability:**  
- This rule applies when the target output (`preview_ready`) fails due to a `missing_processing_prerequisite` error.  
- It applies to workflows where `preview_ready` is a required output, and prior steps install components like `text_ready`, `font_ready`, or `glyph_ready` but omit critical dependencies.  

**Unresolved Cases:**  
- **Uncertain dependencies:** The exact prerequisites for `preview_ready` are not explicitly defined in the evidence. While `text_ready` was installed, the failure suggests additional components (e.g., `layout_ready`, `export_ready`, or `raster_ready`) may be required.  
- **Alternative explanations:** The failure could stem from untested dependencies (e.g., `layout_ready` or `runtime_ready` conflicts) or resource constraints (e.g., insufficient work units).  

**Observations:**  
- The trajectory shows `preview_ready` failed after installing `text_ready`, `font_ready`, and `glyph_ready`, but no `layout_ready` or other potential dependencies.  
- The `candidate_void` error confirms the installation attempt was irreversible, ruling out retries or reordering without resolving prerequisites.  

**Action Guidance:**  
- Always inspect available outputs (`available_outputs`) before installing `preview_ready` to verify all prerequisites are met.  
- Prioritize installing components like `layout_ready` or `export_ready` if they are suspected dependencies.  
- Avoid installing `preview_ready` without confirming its dependencies are fulfilled to prevent voiding the image.  

**Note:** This skill does not establish an "always" rule but highlights a pattern where missing prerequisites lead to failure. Alternative explanations (e.g., resource limits) remain possible but are not ruled out by the evidence.
</trajectory_skill>

<trajectory_skill id="CU12-R13">


### Provisional Skill: Sequential Component Installation for Print Readiness  
**Supported Rules:**  
1. **Prerequisite Installation Order:** Components must be installed in a sequence that ensures all dependencies for `print_ready` are met. The observed trajectory installs `runtime`, `glyph`, `font`, `text`, `raster`, and finally `print` before submission. This suggests a dependency chain where earlier components (e.g., `runtime`, `font`, `text`) are foundational for later steps.  
2. **Independent Reordering:** While the example uses a specific order, the common instructions allow reordering of independent installations. However, the observed success implies that certain components (e.g., `raster`, `text`) may indirectly support `print_ready` through intermediate outputs.  
3. **Submission Condition:** `submit_installation` is valid only when all required outputs (including `print_ready`) are in `available_outputs`.  

**Unresolved Cases:**  
- **Dependency Scope:** The evidence does not explicitly confirm whether `print_ready` depends on all prior components (e.g., `raster`, `text`) or if some are optional. Alternative explanations exist (e.g., `print` could require only `runtime` and `font`).  
- **Work Unit Management:** The trajectory uses 6 work units (starting at 11, ending at 5). While the example avoids overuse, the skill does not specify optimal work unit allocation.  

**Tested Possibility:**  
- Installing `print` after `raster`, `text`, and `font` works in this case.  
**Ruled Out:**  
- Installing `print` before `runtime` or `font` would violate the observed sequence, as it would leave prerequisites unmet.  

**Alternative Explanations:**  
- The order might prioritize component availability rather than strict dependencies. For example, `raster` and `text` could be installed independently of `print` but still contribute to the final output.  

**Applicability:**  
This skill applies to work orders requiring `print_ready`, but the exact component sequence may vary based on hidden dependencies or resource constraints.
</trajectory_skill>