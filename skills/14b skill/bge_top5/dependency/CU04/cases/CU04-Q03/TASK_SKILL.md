<trajectory_skill id="CU04-R01">


### Provisional Skill: Export Installation Sequence

**Supported Rules & Observations**  
- **Dependency Inference**: The trajectory successfully installed `export_ready` only after sequentially installing `runtime_ready`, `glyph_ready`, `font_ready`, `text_ready`, `layout_ready`, and `pdf_ready`. This suggests these components may be prerequisites for `export_ready`, though explicit dependencies are not documented in tool descriptions.  
- **Resource Management**: All installations consumed work units, and submission occurred only after all required outputs were ready. Reusing existing outputs (e.g., `runtime_ready`) was critical to avoid redundant installations.  
- **Submission Timing**: The work order ended with `submit_installation` after confirming `export_ready` and other outputs were available, aligning with the rule to submit when all requested outputs are ready.  

**Unresolved Cases**  
- **Alternative Orders**: The trajectory does not test whether components like `pdf_ready` or `layout_ready` could be omitted or reordered. For example, installing `export_ready` directly might fail if prerequisites are missing, but this was not tested here.  
- **Optional Components**: It is unclear if components like `glyph_ready` or `font_ready` are strictly necessary for `export_ready` or if they were installed as part of a broader workflow.  

**Preserved Explanations**  
- The observed sequence works for this case but may not be universally required. Future tasks should verify if skipping components (e.g., `pdf_ready`) or reordering installations (e.g., `layout_ready` before `font_ready`) would still achieve `export_ready`.  
- The absence of explicit dependencies in tool descriptions means inferred rules must remain provisional.
</trajectory_skill>

<trajectory_skill id="CU04-R04">


### Provisional Skill: Font Installation Prerequisites

**Observed Rules**:  
- Installing `font_ready` is feasible when `runtime_ready` is present (confirmed in step 2).  
- Installing components like `install_pdf` requires unmet prerequisites (e.g., missing dependencies such as `layout_ready` or `raster_ready`, inferred from the irreversible failure in step 4).  

**Applicability**:  
- **Supported**: Font installation succeeds if `runtime_ready` is already present (as in this case).  
- **Unresolved**: The exact prerequisites for `install_pdf` are unspecified in the tool descriptions, leading to an untested assumption about its dependencies.  

**Unresolved Cases**:  
- The failure to install `pdf_ready` could be due to missing dependencies (e.g., `layout`, `raster`) or an unnecessary installation step. The evidence rules out installing `pdf` without its prerequisites but does not confirm whether other components (e.g., `layout`) would resolve this.  

**Alternative Explanations**:  
- The `install_pdf` attempt may have been irrelevant to the task goal (`font_ready`), suggesting the user could have submitted after step 2.  
- Prerequisite dependencies for components are not explicitly documented, requiring further testing to validate assumptions.  

**Preserved Inputs**:  
- `runtime_ready` is a necessary base for installations (confirmed in starting_stock).  
- Independent steps (e.g., `install_glyph`, `install_text`) do not interfere with Font installation.  

**Goal Scope**:  
- Focus on delivering `font_ready` requires avoiding unnecessary installations (e.g., `pdf`) that risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU04-R06">


### Provisional Skill: Glyph Installation and Dependency Handling

**Supported Rules:**
- **Glyph Installation Independence:** Installing `glyph_ready` does not require prior components beyond `runtime_ready`, which was already present in the starting stock. This allows Glyph to be installed directly without intermediate steps.
- **Installation Order Sensitivity:** Installing non-Glyph components (e.g., `screen_ready`, `font_ready`, `text_ready`) after Glyph does not inherently invalidate the image, but subsequent installations (e.g., `install_print`) may trigger dependency failures if prerequisites are unmet.

**Applicability:**
- **Glyph as Standalone Target:** When the required output is `glyph_ready`, prioritize installing Glyph directly if `runtime_ready` is already present. This minimizes calls and avoids unnecessary installations.
- **Dependency-Driven Failures:** The failure during `install_print` indicates a missing prerequisite not explicitly documented in the trajectory. This suggests that `install_print` depends on an untested component or condition (e.g., `layout_ready`, `export_ready`, or a specific resource state).

**Unresolved Cases:**
- **Print Dependency Unknown:** The evidence rules out installing `print_ready` without its prerequisites, but the exact dependencies (e.g., `layout_ready`, `export_ready`, or resource thresholds) remain untested in this case.
- **Alternative Paths:** It is unclear whether reordering installations (e.g., installing `layout_ready` before `print_ready`) or adjusting resource allocation could resolve the failure. The trajectory does not test these possibilities.

**Observations:**
- The trajectory confirms that `glyph_ready` can be achieved with a single call if `runtime_ready` is preloaded.
- The attempt to install `print_ready` failed due to a "missing_processing_prerequisite," but no prior steps explicitly violated dependency rules. This implies an untested dependency exists for `print_ready`. 

**Preserved Alternatives:**
- Other components (e.g., `layout_ready`, `export_ready`) may serve as prerequisites for `print_ready` but were not installed in this case.
- The failure does not invalidate the possibility of installing `print_ready` in a different context with proper dependencies.
</trajectory_skill>

<trajectory_skill id="CU04-R10">


### Provisional Skill: PDF Installation Prerequisites

**Supported Rules:**  
- Installing `pdf_ready` requires completing prerequisite components before attempting installation.  
- The trajectory shows that installing `pdf_ready` failed due to a "missing_processing_prerequisite," even after installing `glyph_ready` and `screen_ready`. This confirms that **glyph and screen alone are insufficient** for PDF installation.  

**Applicability:**  
- Prerequisite checks must be performed before installing `pdf_ready`. The initial stock included `runtime_ready`, but additional dependencies (e.g., `layout_ready`, `font_ready`, or others) may be required.  

**Unresolved Cases:**  
- The exact prerequisites for `pdf_ready` are not explicitly documented in the provided context. Alternative explanations include dependencies on `layout_ready`, `font_ready`, or `raster_ready`, which were not tested in this trajectory.  
- The order of installation (e.g., `layout` before `pdf`) remains unverified.  

**Observations:**  
- The attempt to install `pdf_ready` after `glyph` and `screen` failed, ruling out those two as sufficient prerequisites.  
- No other components were installed before the failed `pdf` attempt, leaving unresolved whether other components (e.g., `layout`, `font`) might be required.  

**Preserved Alternatives:**  
- The failure does not rule out the possibility that `pdf_ready` could depend on a different combination of components or a different installation order. Further testing is needed to confirm dependencies.
</trajectory_skill>

<trajectory_skill id="CU04-R13">


### Provisional Skill: Print Installation Dependency Chain

**Observed Rule:**  
To achieve `print_ready`, the trajectory installed components in this sequence: `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `pdf_ready` → `raster_ready` → `print_ready`. Each installation added a new output to the image, suggesting a potential dependency chain where later components require prior ones.

**Applicability:**  
The evidence establishes that installing `print_ready` required first installing `glyph`, `font`, `text`, `layout`, `pdf`, and `raster` in this order. This sequence may reflect implicit prerequisites, as installing a component with missing prerequisites voids the image. However, this trajectory alone does not confirm these are universal requirements—only that they worked in this case.

**Unresolved Cases:**  
- **Untested Possibilities:** Could `print_ready` be installed without some of these intermediate components (e.g., skipping `pdf_ready` or `raster_ready`)?  
- **Evidence-Ruled-Out Cases:** Installing `print_ready` directly without first installing `glyph_ready` or `font_ready` would fail, as the image was not voided during this trajectory, implying these steps were necessary here.  

**Alternative Explanations:**  
The sequence might reflect arbitrary installation order rather than strict dependencies. For example, `layout_ready` and `pdf_ready` might not be prerequisites for `print_ready` but were installed coincidentally. The starting_stock already included `runtime_ready`, which may or may not be related to the chain.  

**Preserved Inputs/Operations:**  
- Reuse of `runtime_ready` from starting_stock.  
- Independent installation of components (e.g., `glyph`, `font`, `text`) before `print_ready`.  
- Goal scope: Deliver `print_ready` with minimal calls.  

**Note:** This skill is provisional and context-specific. Future tasks should test whether intermediate components are strictly required or merely coincidental in this case.
</trajectory_skill>