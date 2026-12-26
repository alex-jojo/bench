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

<trajectory_skill id="CU02-R04">


### Provisional Skill: Font Installation Dependency

**Observed Conditions**  
- `runtime_ready` is a prerequisite for installing `font_ready` (confirmed by successful installation of `font_ready` after `runtime_ready` was present).  
- Installing `font_ready` directly is valid when `runtime_ready` is already available (no intermediate steps required).  
- Installing unrelated components (e.g., `install_pdf`) after meeting the required output (`font_ready`) voids the image due to **missing_processing_prerequisite**, indicating dependencies for non-required components may exist but were not tested here.  

**Supported Rules**  
1. **Runtime Dependency**: `font_ready` requires `runtime_ready` (evidenced by successful installation after `runtime_ready` was present).  
2. **Single-Use Installation**: Installing a component twice or installing with missing prerequisites (e.g., `pdf_ready` without untested dependencies) voids the image.  

**Unresolved Cases**  
- Whether `pdf_ready` (or other components) requires additional prerequisites beyond `runtime_ready` remains untested. The failure to install `pdf_ready` does not confirm its dependencies but rules out the possibility that `runtime_ready` alone suffices.  

**Alternative Explanations**  
- The `pdf_ready` failure might stem from a missing component unrelated to `font_ready` (e.g., `layout_ready` or `export_ready`). However, this is speculative and not confirmed by the trajectory.  

**Actionable Insight**  
Prioritize installing `font_ready` directly when `runtime_ready` is present. Avoid installing non-required components unless prerequisites are explicitly verified.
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