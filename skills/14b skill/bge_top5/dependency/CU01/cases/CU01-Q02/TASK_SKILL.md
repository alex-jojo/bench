<trajectory_skill id="CU01-R01">


### Provisional Skill: Component Installation Order for Export Readiness

**Observed Rule**:  
The Export component requires prior installation of Runtime, Glyph, Font, Text, Layout, and PDF components in the observed sequence. The trajectory shows these installations occurred in a specific order before Export was installed, suggesting potential dependencies (e.g., Runtime as a base layer, PDF as a prerequisite for Export).

**Applicability**:  
- Install components in a sequence that builds foundational layers (Runtime, Glyph, Font, Text) before higher-level dependencies (Layout, PDF).  
- Ensure all components listed in `available_outputs` are installed before attempting Export.  
- Submit only when `export_ready` is confirmed via inspection.  

**Unresolved Cases**:  
- No evidence confirms whether components like `preview_ready` or `print_ready` are required for Export.  
- Alternative installation orders (e.g., skipping `glyph_ready` or `text_ready`) are untested and could be valid if dependencies differ.  
- The example does not rule out parallel installation of independent components (e.g., `font_ready` and `raster_ready`).  

**Preserved Explanations**:  
- The observed sequence may reflect supplier-specific dependencies, not universal rules.  
- A failed attempt to install Export before PDF would invalidate the image, but this was not tested here.  
- Work units and call limits constrain optimal ordering but are not directly tied to technical dependencies.
</trajectory_skill>

<trajectory_skill id="CU01-R02">


### Provisional Skill: Export Dependency Identification

**Observed Conditions**  
- Installing `export_ready` failed with "missing_processing_prerequisite" after installing `glyph_ready` and `raster_ready`, despite `runtime_ready` being present in starting_stock.  
- The failure occurred when attempting `install_export` directly, suggesting a dependency not satisfied by the installed components.  

**Established Rules**  
- **Export requires a prerequisite not met in this case.** The trajectory confirms that installing `export_ready` alone is insufficient; an untested dependency (e.g., `layout_ready`, `pdf_ready`, or another component) likely must be installed first.  
- **Installation order matters for dependencies.** Installing `raster_ready` before `export_ready` did not resolve the prerequisite issue, implying a specific sequence or additional component is required.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled out:** `runtime_ready` alone is insufficient for `export_ready` (as `runtime_ready` was already present but the failure occurred).  
- **Untested:** Whether `layout_ready`, `pdf_ready`, or another component is required as a prerequisite for `export_ready`.  

**Alternative Explanations**  
- The missing prerequisite could be a component not listed in the available_outputs (e.g., a hidden dependency).  
- The dependency might require a specific installation order (e.g., `layout_ready` must precede `export_ready`).  

**Actionable Insight**  
To fulfill `export_ready`, identify and install the untested prerequisite component(s) before attempting `install_export`. Prioritize components like `layout_ready` or `pdf_ready` based on typical dependency hierarchies.
</trajectory_skill>

<trajectory_skill id="CU01-R07">


### Provisional Skill: Layout Installation Sequence

**Supported Rules:**  
- To achieve `layout_ready`, the trajectory shows a sequence of installations: `install_runtime` → `install_glyph` → `install_font` → `install_text` → `install_layout`, followed by `submit_installation`. This sequence successfully delivered the required output without voiding the image.  
- The observations establish that installing `Runtime`, `Glyph`, `Font`, and `Text` prior to `Layout` was valid in this case, implying potential dependencies or prerequisites for `Layout`.  

**Applicability:**  
- This sequence is applicable when the starting stock has no pre-installed components and the required output is `layout_ready`. It aligns with the rule to "install only the missing components needed for required_output," as all intermediate outputs (`runtime_ready`, `glyph_ready`, etc.) were newly added.  

**Unresolved Cases:**  
- **Untested Possibility:** Some earlier components (e.g., `Font`, `Text`) might not be strictly required for `Layout`, but their inclusion in this case does not rule out alternative paths.  
- **Evidence-Ruled-Out Cases:** Installing `Layout` directly without prior installations would have failed here, as the trajectory explicitly required the preceding steps.  

**Alternative Explanations:**  
- The order of independent installations (e.g., `Glyph` before `Font`) may be reorderable, as the instructions permit reordering "independent legal installations."  
- The necessity of `Runtime` as a prerequisite for `Layout` is inferred but not explicitly documented in the tool definitions.  

**Preserved Inputs/Constraints:**  
- The work order required minimal calls and submission only when `layout_ready` was achieved.  
- The use of `inspect` was not needed here, as the trajectory proceeded without ambiguity.  

This skill reflects the observed dependencies in this instance while acknowledging that single-case evidence cannot confirm universal rules.
</trajectory_skill>

<trajectory_skill id="CU01-R16">


### Provisional Skill: Dependency Resolution for Component Installation

**Observed Rules:**
- Installing a component (e.g., `install_pdf`) requires prerequisite components to be already installed. In this case, attempting `install_pdf` failed with a "missing_processing_prerequisite" error, indicating a dependency (likely `layout_ready` or `export_ready`, not present in available_outputs) was unmet.
- The required output (`raster_ready`) was achieved in step 4, but subsequent installations (e.g., `install_screen`, `install_pdf`) introduced unnecessary risks. The work order ended due to the irreversible failure of `install_pdf`.

**Applicability:**
- Always verify prerequisites for a component before installation. For example, `install_pdf` may depend on `layout_ready` or `export_ready`, which were never installed in this trajectory.
- Avoid installing components beyond the minimal set required for `required_output` (here, `raster_ready`). Installing extraneous components (e.g., `screen_ready`, `pdf_ready`) increases the risk of violating dependencies or exhausting work units.

**Unresolved Cases:**
- The exact prerequisites for `install_pdf` (or other components) are not explicitly documented in the tool descriptions. This trajectory only confirms that at least one prerequisite was missing, but does not rule out other possibilities (e.g., `runtime_ready` alone might not suffice for `pdf_ready`).
- Alternative explanations: The failure could stem from a missing resource (e.g., `base_worksheets`) or an invalid installation order unrelated to direct dependencies (e.g., `install_screen` interfering with `install_pdf`).

**Preserved Inputs/Operations:**
- `install_glyph`, `install_font`, `install_text`, and `install_raster` were valid and contributed to `raster_ready` without errors. Reuse these if required for similar tasks.
</trajectory_skill>

<trajectory_skill id="CU01-R20">


### Provisional Skill: Text Installation Prerequisites and Submission Timing

**Supported Rules:**
- To achieve `text_ready`, install the `text` component **after** ensuring `runtime_ready` is present (already supplied in starting_stock).
- Installing `font` and `glyph` before `text` may be optional or preparatory, but they did not block `text` installation in this case.
- **Do not install unrelated components** (e.g., `pdf`) unless explicitly required for the target output. Such installations risk voiding the image due to unmet prerequisites.

**Applicability:**
- This applies to work orders targeting `text_ready` where `runtime_ready` is already available.
- Submission should occur **immediately after** `text_ready` is achieved (e.g., after Step 3 in the trajectory) to avoid unnecessary actions that could trigger irreversible failures.

**Unresolved Cases:**
- It is unclear whether `font` and `glyph` are actual prerequisites for `text` or if their installation was coincidental. The evidence does not confirm a dependency chain between them.
- The failure in Step 4 (installing `pdf`) was unrelated to the target output and likely a result of an incorrect assumption about required components.

**Alternative Explanations:**
- The `font` and `glyph` installations might have been redundant but harmless in this case.
- The installer may have misunderstood the required output, leading to an unnecessary `pdf` installation.
</trajectory_skill>