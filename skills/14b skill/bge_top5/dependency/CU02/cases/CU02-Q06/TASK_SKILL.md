<trajectory_skill id="CU02-R01">


### Provisional Skill: Export Component Installation Sequence

**Observed Rule:**  
In this case, installing the `Export` component required prior installation of `Runtime`, `Glyph`, `Font`, `Text`, `Layout`, and `PDF` components in sequence. The successful submission of `export_ready` depended on completing these intermediate installations first, as evidenced by the incremental availability of outputs after each step.

**Applicability:**  
This sequence suggests potential dependencies between components (e.g., `Runtime` as a foundational prerequisite, `Glyph`/`Font`/`Text` for rendering, `Layout`/`PDF` for formatting). However, the public instructions allow reordering of independent legal installations, so this sequence may not be universally required.

**Unresolved Cases:**  
- **Untested Possibility:** Could `Export` be installed directly if only `Runtime` is present, bypassing other components? The evidence does not rule this out.  
- **Evidence-Ruled-Out Possibility:** Installing `Export` without first installing `Runtime` (or other intermediate components) would fail here, as `Runtime` was explicitly installed before `Export` in this trajectory.  

**Alternative Explanations Preserved:**  
The observed sequence may reflect a specific supplier-locked dependency chain, but the public task allows for independent installations. Future tasks should test whether subsets of these components (e.g., omitting `Glyph` or `PDF`) could still enable `export_ready` under different starting conditions.  

**Key Constraint:**  
Installation attempts must avoid redundant steps (e.g., reinstalling already-ready components) to prevent voiding the image. Inspect tool use is recommended to validate prerequisites before installation.
</trajectory_skill>

<trajectory_skill id="CU02-R02">


### Provisional Skill: Export Dependency Resolution

**Observed Rule:**  
Installation of the `export_ready` component requires prerequisite components beyond `runtime_ready`. In this case, installing `export_ready` directly failed with a "missing_processing_prerequisite" error after installing `glyph_ready` and `raster_ready`, indicating incomplete dependency fulfillment.

**Applicability:**  
- **Established:** The Export component cannot be installed unless all its dependencies are satisfied. The failure here confirms that at least one prerequisite was unmet.  
- **Untested Possibilities:** The exact set of required dependencies for `export_ready` remains unresolved (e.g., whether `layout_ready`, `pdf_ready`, or another component is needed).  
- **Ruled Out:** Installing `export_ready` without addressing its prerequisites will irreversibly void the image, as demonstrated by the failed attempt in this trajectory.

**Preserved Alternatives:**  
- The missing prerequisite could be a direct dependency (e.g., `layout_ready`) or an indirect one (e.g., a combination of `pdf_ready` and `preview_ready`).  
- The order of installation may influence dependency resolution, though this trajectory does not test reordered steps.  

**Action Guidance:**  
Before installing `export_ready`, inspect available outputs to identify unmet dependencies. Reuse existing components like `runtime_ready` and install only missing prerequisites. Submissions should occur only when all required outputs (including dependencies) are confirmed ready.
</trajectory_skill>

<trajectory_skill id="CU02-R06">


### Provisional Skill: Glyph Installation Prerequisites

**Observed Rule:**  
Installing the `preview_ready` component requires unmet prerequisites. The trajectory shows that attempting `install_preview` after installing `glyph`, `raster`, `font`, and `text` resulted in a `missing_processing_prerequisite` error, voiding the image. This establishes that `preview` depends on components not yet installed or inferred from the available outputs.

**Applicability:**  
- **Confirmed Dependency:** The failure to install `preview` indicates a missing prerequisite (e.g., `layout_ready`, `export_ready`, or another untested component).  
- **Untested Possibility:** Installing `layout` or `export` before `preview` might resolve the dependency.  
- **Evidence-Ruled-Out Case:** Installing `preview` without its required dependencies is invalid, as demonstrated by the irreversible failure in the trajectory.

**Alternative Explanations:**  
- The missing prerequisite could be a component not installed in this trajectory (e.g., `layout` or `runtime` dependencies).  
- The `runtime_ready` in starting_stock may not satisfy `preview`’s requirements, necessitating additional installations.  

**Preserved Scope:**  
Focus on delivering `glyph_ready` while avoiding invalid installations. Reorder steps to test dependencies (e.g., install `layout` before `preview`) if `preview` is required. Do not assume all components are independent.
</trajectory_skill>

<trajectory_skill id="CU02-R08">


### Provisional Skill: Layout Installation Prerequisites

**Observed Conditions**  
- The required output `layout_ready` was achieved after installing `install_layout` (Step 4).  
- Subsequent installation of `install_preview` (Step 6) failed due to a `missing_processing_prerequisite`, voiding the image.  
- The initial `starting_stock` included `runtime_ready`, but no other components were pre-installed.  

**Supported Rules**  
1. **Install Only Required Components**: The task required `layout_ready`. Installing unrelated components (e.g., `glyph`, `font`, `text`, `raster`, `preview`) introduced unnecessary risk.  
2. **Submit Immediately Upon Requirement Fulfillment**: After `layout_ready` was confirmed (Step 4), the work order should have been submitted to avoid subsequent errors.  
3. **Prerequisite Dependency Inference**: `install_preview` likely requires unmet dependencies (e.g., `print_ready` or `export_ready`), which were never installed.  

**Unresolved Cases**  
- **Untested Possibility**: `layout_ready` might depend on `font_ready` or `glyph_ready` (installed before Step 4). However, the system did not explicitly enforce this, and the task succeeded until Step 6.  
- **Evidence-Ruled-Out**: Installing `preview` without its prerequisites (e.g., `print` or `export`) is invalid, as confirmed by the `missing_processing_prerequisite` error.  

**Actionable Insight**  
Focus on minimal installation paths: confirm `layout_ready` is achieved, then submit immediately. Avoid speculative installations of components not tied to the required output.
</trajectory_skill>

<trajectory_skill id="CU02-R14">


### Provisional Skill: Print Component Installation Dependency

**Observed Conditions**  
- The required output `print_ready` was not achieved in the trajectory.  
- The attempt to install `preview_ready` failed due to a `missing_processing_prerequisite`, indicating that `preview` depends on unmet dependencies (not explicitly identified in the evidence).  
- The initial state included `runtime_ready`, but no other components were pre-installed.  

**Supported Rules**  
1. **Direct Installation of Print**: The `install_print` tool produces `print_ready` directly, with no explicit prerequisites listed in the tool description. This suggests that `print_ready` may not require intermediate components like `preview` or `layout`.  
2. **Avoid Unnecessary Components**: Installing unrelated components (e.g., `preview`) risks voiding the image if their prerequisites are unmet, as seen in the failed step.  

**Unresolved Cases**  
- Whether `print_ready` implicitly depends on other components (e.g., `layout` or `export`) not explicitly stated in the tool descriptions.  
- The exact prerequisites for `preview` (e.g., whether `layout_ready` or `export_ready` is required).  

**Alternative Explanations**  
- The failure to achieve `print_ready` may have resulted from not installing `install_print` directly, rather than from unmet dependencies of `print`.  
- The `missing_processing_prerequisite` error during `preview` installation could stem from missing components unrelated to the `print` task (e.g., `layout_ready`).  

**Actionable Insight**  
Prioritize installing `install_print` directly to achieve `print_ready`, avoiding intermediate components unless explicitly required by the task. Inspect available outputs and prerequisites before installing non-essential tools.
</trajectory_skill>