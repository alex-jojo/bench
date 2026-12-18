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