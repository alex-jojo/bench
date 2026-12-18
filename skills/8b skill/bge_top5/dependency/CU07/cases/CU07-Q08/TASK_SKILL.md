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

<trajectory_skill id="CU07-R02">


### Skill: Export Installation Prerequisites  
**Supported Rules:**  
- **Dependency Rule:** Installing `export_ready` requires prerequisite components not explicitly listed in starting_stock or earlier steps.  
- **Single-Use Constraint:** Installing a component with missing prerequisites voids the image, ending the order.  
- **Reordering Flexibility:** Independent installations (e.g., `font_ready`, `text_ready`) can be performed before critical dependencies.  

**Observations:**  
- The trajectory failed when attempting `install_export` due to a `missing_processing_prerequisite` error.  
- Starting_stock included `glyph_ready` and `runtime_ready`, but `export_ready` required additional components (e.g., `layout_ready`, `pdf_ready`, or others) not installed.  
- `font_ready` and `text_ready` were installed, but these are unrelated to export dependencies.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `export_ready` remain unidentified. Possible candidates include `layout_ready`, `pdf_ready`, or `raster_ready`, but this requires further testing.  
- The failure does not confirm or deny whether `layout` or `pdf` components are strictly required, as the error could stem from any unmet dependency.  

**Action Guidance:**  
- Prioritize installing suspected prerequisites (e.g., `layout`, `pdf`, or `raster`) before attempting `install_export`.  
- Use `inspect` to verify available_outputs and ensure all dependencies are met before proceeding.  
- Avoid installing `export` prematurely without confirming prerequisite completeness.  

**Note:** This skill does not establish an "always" rule. The failure in this case rules out the possibility of installing `export_ready` without prerequisites, but alternative dependencies may exist in other scenarios.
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

<trajectory_skill id="CU07-R08">


### Provisional Skill: Layout Installation Dependency Chain  
**Supported Rules:**  
- **layout_ready** requires **glyph_ready**, **font_ready**, **text_ready**, and **runtime_ready** (from starting stock).  
- Install components in the order: `glyph → font → text → layout` to ensure prerequisites are met.  
- Independent installations (e.g., `screen`, `export`) may be added afterward but are not required for the target output.  

**Observations:**  
- The trajectory successfully produced `layout_ready` after installing `glyph`, `font`, `text`, and leveraging `runtime_ready` from starting stock.  
- **export_ready** failed due to a missing prerequisite (not explicitly identified in the evidence), but this does not invalidate the completion of `layout_ready`.  

**Unresolved Cases:**  
- The failure of `install_export` may stem from unobserved dependencies (e.g., `raster_ready` or `pdf_ready`), but this is unrelated to the `layout_ready` task.  
- The sequence `glyph → font → text → layout` is validated here, but alternative paths (e.g., skipping `text`) could still be viable in other contexts.  

**Applicability:**  
This skill applies to work orders requiring `layout_ready` where `runtime_ready` is pre-installed. It does not address scenarios where `layout_ready` depends on additional components not listed in the starting stock.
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