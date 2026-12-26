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

<trajectory_skill id="CU02-R09">


### Provisional Skill: PDF Installation Prerequisites

**Supported Rules:**  
- To achieve `pdf_ready`, installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, and `layout_ready` prior to `install_pdf` is a valid sequence in this case. The successful completion of these steps before `install_pdf` (step 6) suggests a potential dependency chain or order of operations required for PDF readiness.  

**Applicability:**  
- This sequence worked under the given constraints (no irreversibly failed operations, all installations completed without voiding the image). However, the public rules do not explicitly define dependencies between components, so this sequence is inferred from this single successful example.  

**Unresolved Cases:**  
- **Untested Possibility:** Alternative installation orders (e.g., skipping `glyph_ready` or reordering `font_ready`/`text_ready`) may also succeed, as the rules do not mandate strict dependencies.  
- **Evidence-Ruled-Out Case:** Installing `pdf_ready` without first installing `runtime_ready` (which provides foundational execution capability) is unlikely to succeed, as `runtime_ready` was installed first in this trajectory and no prior failure occurred.  

**Preserved Alternatives:**  
- The rules allow reordering of "independent legal installations," so other valid paths may exist. This example does not prove that the observed sequence is universally required.
</trajectory_skill>

<trajectory_skill id="CU02-R12">


### Provisional Skill: Preview Installation Dependency

**Observed Rules:**  
- Installing `preview_ready` requires prior installation of `layout_ready`. The attempt to install `preview` failed with a "missing_processing_prerequisite" error after installing `glyph`, `font`, and `text`, indicating that `layout` was not present.  
- The starting stock included `runtime_ready`, but no other components were pre-installed.  

**Applicability:**  
- To install `preview_ready`, `layout_ready` must be installed first. This is inferred from the irreversible failure when attempting `install_preview` without it.  

**Unresolved Cases:**  
- **Untested possibility:** Could `preview` depend on additional components beyond `layout` (e.g., `raster` or `export`)? The evidence does not confirm or rule this out.  
- **Alternative explanation:** The failure might stem from insufficient work units or a different missing prerequisite (e.g., `runtime` version incompatibility), but the error message explicitly cites a "missing_processing_prerequisite," pointing to a dependency gap.  

**Preserved Actions:**  
- Reuse `runtime_ready` from starting stock.  
- Install `layout_ready` before attempting `preview_ready`.  
- Avoid redundant installations (e.g., `glyph`, `font`, `text` were installed but not required for `preview`).  

**Goal Scope:**  
- Focus on installing only `layout_ready` and `preview_ready` to meet the required output, minimizing calls and work units.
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