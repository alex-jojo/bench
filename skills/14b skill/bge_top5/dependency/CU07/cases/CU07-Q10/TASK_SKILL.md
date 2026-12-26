<trajectory_skill id="CU07-R01">


### Provisional Skill: Component Installation Order for Export Readiness

**Observed Rule**:  
To achieve `export_ready`, install components in a sequential order: **glyph → font → text → layout → raster → pdf → export**, reusing existing `runtime_ready` from starting_stock. Each installation adds its output to `available_outputs` and consumes 1 work unit. Submit once `export_ready` is confirmed.

**Applicability**:  
- **Prerequisites**: Components appear to depend on prior installations (e.g., `export` requires `pdf`, which requires `raster`, etc.).  
- **Reuse**: `runtime_ready` is pre-existing and unused in this trajectory.  
- **Submission**: Only occurs after all required outputs (including `export_ready`) are present.  

**Unresolved Cases**:  
- **Alternative Orders**: The evidence does not rule out reordering independent components (e.g., `font` and `glyph` might be interchangeable if dependencies are met).  
- **Missing Prerequisites**: Installing a component with unmet dependencies (e.g., skipping `raster` and installing `pdf`) would void the image, but this was not tested here.  
- **Optional Components**: Whether intermediate components like `text` or `layout` are strictly required for `export_ready` remains unproven (this trajectory includes them, but their necessity is not validated).  

**Preserved Explanations**:  
- The observed sequence worked for this task, but dependencies may vary across instances.  
- `runtime_ready` is a base prerequisite, but no explicit dependency rules are provided in the tool definitions.  
- Work units and call limits constrain actions but were not exhausted in this case.  

**Key Constraint**:  
A single trajectory cannot confirm universal rules (e.g., "always install `glyph` first"). Future tasks must test alternative sequences to validate dependencies.
</trajectory_skill>

<trajectory_skill id="CU07-R06">


### Provisional Skill: Glyph Installation Prerequisite Awareness

**Observed Conditions:**  
- Installing `glyph_ready` succeeded when no other components were present, confirming it requires no prerequisites beyond the initial `runtime_ready`.  
- Subsequent installations of `font_ready`, `text_ready`, and `layout_ready` did not trigger failures, suggesting they are independent or compatible with `glyph_ready`.  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error, indicating a dependency not satisfied by the current `available_outputs` (font, glyph, layout, runtime, text).  

**Supported Rules:**  
1. **Glyph Independence:** `install_glyph` can be executed directly if `runtime_ready` is present (as in this case).  
2. **Prerequisite Enforcement:** Installing components like `preview_ready` requires unmet dependencies (unknown from this data) that are not automatically resolved by prior steps.  

**Unresolved Cases:**  
- The exact prerequisite(s) for `preview_ready` are unspecified. The failure could stem from missing components (e.g., `screen_ready`, `raster_ready`) or an order-dependent conflict.  
- No evidence rules out that `preview_ready` might depend on `layout_ready` (installed earlier) or another untested component.  

**Preserved Alternatives:**  
- The failure might require installing a different component (e.g., `install_screen`) before `preview_ready`.  
- The error could reflect a system-wide dependency not captured in the `available_outputs` list.  

**Actionable Insight:**  
Before installing components like `preview_ready`, inspect `available_outputs` and verify all prerequisites explicitly, as the system does not infer dependencies beyond direct installation checks.
</trajectory_skill>

<trajectory_skill id="CU07-R08">


### Provisional Skill: Dependency-Driven Installation Order

**Observed Rules & Applicability**  
- **Runtime Ready as Base Prerequisite**: The initial state included `runtime_ready`, which is required for most components. This was confirmed by the starting_stock and all subsequent installations (glyph, font, text, layout, screen) succeeding without voiding the image.  
- **Sequential Installation Validity**: Installing `glyph`, `font`, `text`, and `layout` in sequence did not trigger failures, suggesting no explicit dependency conflicts between these components.  
- **Export's Missing Prerequisite**: The final attempt to install `export` resulted in `missing_processing_prerequisite`, indicating a dependency not satisfied by the current state (`layout_ready`, `runtime_ready`, etc.). This rules out `export` being installable in this configuration.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Untested**: Whether `export` depends on `layout_ready` (already present) or another uninstalled component (e.g., `pdf`, `raster`).  
- **Ruled Out**: The assumption that `export` could be installed without prerequisites, as the system explicitly rejected it.  

**Alternative Explanations**  
- The failure to install `export` might stem from a hidden dependency (e.g., `pdf_ready` or `raster_ready`) not being part of the required output (`layout_ready`).  
- The task could have been completed at step 4 (after `layout_ready` was achieved) without proceeding to install `export`, which was unnecessary for the target output.  

**Preserved Inputs & Scope**  
- Focus on installing only components required for `layout_ready` (e.g., `glyph`, `font`, `text`, `layout`).  
- Avoid installing components like `export` unless their prerequisites are explicitly confirmed via `inspect`.  

**Goal Scope**  
- Submit immediately after achieving `layout_ready` (step 4) to avoid unnecessary actions that risk voiding the image.
</trajectory_skill>

<trajectory_skill id="CU07-R11">


### Provisional Skill: Preview Dependency Chain

**Observed Rule:**  
To achieve `preview_ready`, the trajectory required sequential installation of:  
`runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `screen_ready` → `preview_ready`.  

**Applicability:**  
This sequence suggests implicit dependencies between components for `preview_ready`, even though no explicit dependencies are defined in the tool descriptions. The observed steps indicate that `preview_ready` cannot be installed without first installing these prerequisites.  

**Unresolved Cases:**  
- **Untested Possibility:** Some components (e.g., `glyph_ready`, `font_ready`) might not be strictly required for `preview_ready` in other scenarios.  
- **Ruled Out:** Installing `preview_ready` directly without prior installation of `runtime_ready`, `layout_ready`, or `screen_ready` would fail (as evidenced by the irreversible voiding rule if prerequisites are missing).  

**Alternative Explanations:**  
The observed sequence may reflect a supplier-specific dependency chain not documented in the tool descriptions. Future tasks should verify whether components like `text_ready` or `glyph_ready` are universally required for `preview_ready` or context-dependent.  

**Preserved Inputs/Operations:**  
- Reuse of `available_outputs` after each installation.  
- Submission only after all required outputs (`preview_ready`) were confirmed.  
- Conservation of work units by avoiding redundant installations.
</trajectory_skill>

<trajectory_skill id="CU07-R12">


### Provisional Skill: Preview Installation Dependency Analysis

**Observed Conditions**  
- Installing `preview_ready` failed with a "missing_processing_prerequisite" error after successfully installing `glyph_ready`, `font_ready`, and `text_ready`.  
- The starting stock included `runtime_ready`, but no other components were pre-installed.  
- The trajectory confirms that `preview_ready` cannot be installed without additional prerequisites beyond `glyph`, `font`, and `text`.  

**Supported Rules**  
1. **Dependency Inference**: `preview_ready` requires components beyond those explicitly installed in the trajectory. The failure indicates a missing dependency (e.g., `layout_ready` or another untested component).  
2. **Single-Use Installation**: Installing a component with unresolved prerequisites voids the image, as seen when `install_preview` failed.  

**Untested Possibilities vs. Ruled-Out Cases**  
- **Ruled Out**: The combination of `glyph`, `font`, and `text` alone is insufficient for `preview_ready`.  
- **Untested**: Whether `layout_ready` (or another component) is a required prerequisite for `preview_ready` remains unconfirmed.  

**Alternative Explanations**  
- The missing prerequisite could be a non-visual component (e.g., `runtime` dependencies not already present).  
- The order of installation might affect success, though this cannot be confirmed from the trajectory.  

**Preserved Scope**  
Focus on identifying prerequisites for `preview_ready` by testing components like `layout` or `raster` in future tasks. Avoid assuming completeness of installed components without explicit validation.
</trajectory_skill>