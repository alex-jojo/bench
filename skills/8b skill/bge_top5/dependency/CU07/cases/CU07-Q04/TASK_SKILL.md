<trajectory_skill id="CU07-R01">


### Provisional Skill: Sequential Component Installation for Export Readiness  
**Supported Rules:**  
- **Dependency Chain:** Installing components in the order `glyph → font → text → layout → raster → pdf → export` ensures all prerequisites for `export_ready` are met. This sequence aligns with the observed trajectory where each step added a new output to `available_outputs`, culminating in `export_ready` being installed last.  
- **Prerequisite Fulfillment:** The required output `export_ready` depends on intermediate components (e.g., `text_ready`, `layout_ready`) being installed first, as their absence would void the image (per the "single-use" rule).  

**Applicability:**  
- This sequence is valid for the specific case where `export_ready` is the target, and the starting stock includes `runtime_ready`.  
- The order may reflect hidden dependencies (e.g., `export` requiring `pdf` or `layout` for functionality), though the problem statement does not explicitly define these relationships.  

**Unresolved Cases:**  
- **Alternative Paths:** The trajectory installs six components beyond `export`, but the required output only necessitates `export_ready`. Other workflows might achieve success by installing fewer components (e.g., skipping `font` or `raster`), though this case does not test such possibilities.  
- **Generalization:** This sequence cannot be universally applied (e.g., to workflows requiring `print_ready` or `preview_ready`). The observed example only validates this path for the specific task.  

**Evidence-Ruled Out:**  
- Installing `export` without prior components (e.g., skipping `text` or `layout`) would void the image, as seen in the "single-use" rule. The trajectory’s success confirms that the full sequence is necessary here.  

**Preserved Alternatives:**  
- The system might allow parallel or reordered installations of independent components (e.g., `install_preview` alongside `install_raster`), but this case does not test such scenarios.  
- The `runtime_ready` starting stock may or may not be a prerequisite for `export_ready`; the trajectory assumes it is already present, but this is not explicitly validated.  

**Conclusion:**  
The observed trajectory supports the sequence of installing intermediate components before `export_ready`, but this is a provisional rule applicable only to the given task. Other workflows or dependencies remain untested.
</trajectory_skill>

<trajectory_skill id="CU07-R04">


### Skill: Font Installation Dependency and Prerequisite Validation  
**Supported Rules:**  
1. **Install Font** requires prior installation of **Glyph** and **Runtime** (since `glyph_ready` and `runtime_ready` were available before `font_ready`).  
2. **Independent installations** (e.g., `text_ready`) can proceed parallel to Font installation.  
3. **Failure in later steps** (e.g., `install_pdf`) does not invalidate prior successful installations (e.g., `font_ready`).  

**Applicability:**  
- Use this skill when the target output is `font_ready`, and the starting stock includes `runtime_ready`.  
- Reorder installations of `install_glyph` and `install_font` to ensure prerequisites are met.  

**Unresolved Cases:**  
- The failure of `install_pdf` (due to "missing_processing_prerequisite") may stem from untested dependencies (e.g., `layout_ready` or `export_ready`), but this is not confirmed.  
- A single successful Font installation does not guarantee compatibility with all subsequent components (e.g., PDF).  

**Evidence Rules Out:**  
- The Font installation itself was valid and completed without voiding the image.  
- The failure of `install_pdf` is unrelated to the Font installation, as the prerequisite issue was detected during PDF processing.  

**Preserved Alternatives:**  
- The PDF failure could involve missing components (e.g., `layout_ready`) or resource constraints (work units).  
- The order of installations (e.g., Text or Preview) may affect final outcomes but is not explicitly tied to Font readiness.
</trajectory_skill>

<trajectory_skill id="CU07-R07">


### Provisional Skill: Layout Installation Sequence  
**Supported Rules:**  
- To achieve `layout_ready`, install components in the observed order: `runtime`, `glyph`, `font`, `text`, then `layout`. This sequence ensures all prerequisites are met for the final submission.  
- **Untested Possibility:** The order of installing `runtime`, `glyph`, `font`, and `text` may not be strictly required, as the system allows reordering independent installations. This example does not confirm or deny dependencies between components.  
- **Evidence Rules Out:** Installing `layout` without prior components (e.g., skipping `text` or `font`) would void the image, as seen in the trajectory's irreversible failure mechanism.  

**Alternative Explanations:**  
1. The observed sequence could reflect dependencies (e.g., `layout` requires `text`, which requires `font`).  
2. The order may be arbitrary, with `layout` relying on implicit prerequisites not explicitly stated in the rules.  

**Applicability:** This skill applies to work orders requiring `layout_ready` and starting with no pre-installed components. It does not generalize to all scenarios, as dependencies may vary.  

**Unresolved Cases:**  
- Whether `runtime`, `glyph`, `font`, and `text` are prerequisites for `layout` remains unverified.  
- The role of `work_units` and `remaining_calls` in enforcing installation order is not explicitly tied to this trajectory.
</trajectory_skill>

<trajectory_skill id="CU07-R14">


### Skill: Print Installation Dependency  
**Supported Rules:**  
- Install `print_ready` only after ensuring all prerequisites (e.g., `preview_ready`) are installed.  
- Verify `available_outputs` before attempting `install_print` to avoid missing dependencies.  

**Observations:**  
- The trajectory failed at `install_print` due to a `missing_processing_prerequisite`.  
- At the time of failure, `preview_ready` was not in `available_outputs`, despite `layout_ready`, `text_ready`, and `runtime_ready` being present.  
- The starting stock included `runtime_ready`, but no other components were pre-installed.  

**Unresolved Cases:**  
- The exact prerequisite for `print_ready` is untested. While `preview_ready` was absent, other components (e.g., `layout_ready`) were present.  
- The error could stem from an unobserved dependency or a misalignment in the installation order.  

**Alternative Explanations:**  
- The failure might not be due to `preview_ready` but another unlisted prerequisite (e.g., `export_ready` or `raster_ready`).  
- The `layout_ready` component might have an implicit dependency not captured in the available outputs.  

**Applicability:**  
This skill applies when `print_ready` is required, emphasizing the need to inspect `available_outputs` before installation. It does not establish an "always" rule, as dependencies may vary across instances.
</trajectory_skill>

<trajectory_skill id="CU07-R16">


### Provisional Skill: Raster Installation as a Prerequisite

**Supported Rules:**  
1. **Installation Order:** Raster (`raster_ready`) must be installed before other components (e.g., PDF, Layout, Screen) to avoid dependency failures.  
2. **Target Focus:** The required output (`raster_ready`) should be prioritized over non-essential components (e.g., Glyph, Font, Text) to ensure the work order’s goal is met.  
3. **Dependency Validation:** Installing components without verifying prerequisite readiness (e.g., Raster) risks irreversible failures, as seen in the trajectory’s PDF installation failure.  

**Applicability:**  
- This rule applies to work orders requiring `raster_ready` as the final output.  
- It is valid when the starting stock includes `runtime_ready` but not `raster_ready`.  

**Unresolved Cases:**  
- **Alternative Path:** Could installing non-essential components (e.g., Glyph, Font) first still allow Raster to be installed later without voiding the image? The evidence does not confirm this.  
- **Parallel Installation:** Might independent installations (e.g., Raster and PDF) be reordered without conflict? The trajectory’s failure suggests dependencies may require sequential installation.  

**Observations:**  
- The trajectory failed due to a missing prerequisite (`raster_ready`) when attempting PDF installation, not because of the PDF step itself.  
- No step in the trajectory installed `raster_ready`, indicating the skill’s necessity to prioritize it.  

**Untested Possibility:**  
- Could installing `raster_ready` after other components (e.g., Glyph, Font) still satisfy the required output without voiding the image? The evidence does not rule this out, but the failure suggests dependencies may require Raster to be installed first.  

**Conclusion:**  
The trajectory’s failure highlights the criticality of `raster_ready` as a prerequisite. Future tasks should prioritize installing `raster_ready` before other components to avoid dependency errors.
</trajectory_skill>