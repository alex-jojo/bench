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

<trajectory_skill id="CU07-R02">


### Provisional Skill: Export Dependency Inference

**Observed Conditions**:  
- Installing `export_ready` failed with a "missing_processing_prerequisite" error after installing `font_ready`, `text_ready`, and using existing `glyph_ready`, `runtime_ready`.  
- The error implies a dependency chain: `export` requires components beyond those already installed or inferred from `starting_stock`.  

**Supported Rule**:  
- **Export requires a prerequisite not satisfied by glyph, runtime, font, or text alone**. The failure indicates a missing dependency (e.g., `layout_ready`, `preview_ready`, or another untested component).  

**Untested Possibilities**:  
- **Possibility**: `layout_ready` or `preview_ready` is a required prerequisite for `export_ready`.  
- **Evidence-Ruled Out**: The failure does not confirm dependencies on `font_ready` or `text_ready` (both were installed but did not satisfy export).  

**Actionable Insight**:  
- Future tasks requiring `export_ready` must first verify and install unresolved prerequisites (e.g., `layout`, `preview`) before attempting export installation.  

**Alternative Explanations**:  
- The missing prerequisite could be a supplier-locked component not listed in `starting_stock` or a dependency requiring multiple prior installations.  

**Preserved Scope**:  
- Focus on resolving dependencies for `export_ready` without assuming universal rules (e.g., "always install layout before export").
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

<trajectory_skill id="CU07-R13">


### Provisional Skill: Print Installation Sequence

**Observed Rule**:  
To achieve `print_ready`, install components in this sequence:  
`runtime_ready` → `glyph_ready` → `font_ready` → `text_ready` → `layout_ready` → `raster_ready` → `print_ready`.  

**Applicability**:  
- This sequence successfully delivered `print_ready` in the provided trajectory.  
- Each installation step incremented `available_outputs` without voiding the image, suggesting no missing prerequisites in this order.  
- The `inspect` tool could confirm dependencies by checking `episode_completed_operations` for prior installations.  

**Unresolved Cases**:  
- **Untested Possibility**: Alternative orders (e.g., installing `font_ready` before `glyph_ready`) might also work if dependencies are not strictly linear.  
- **Evidence-Ruled-Out Case**: Installing `print_ready` directly without prior components would fail (as seen in the trajectory, where all intermediate steps were required).  

**Preserved Alternatives**:  
- The trajectory does not confirm whether partial installations (e.g., skipping `raster_ready`) could suffice for `print_ready`.  
- No evidence rules out reordering independent components (e.g., `font_ready` and `layout_ready`).  

**Constraints**:  
- Installation attempts consume work units; prioritize steps with minimal resource cost.  
- Submit only when `print_ready` is in `available_outputs`.
</trajectory_skill>

<trajectory_skill id="CU07-R20">


### Provisional Skill: Text Installation Dependency Chain

**Supported Rules:**
- To achieve `text_ready`, install **glyph** → **font** → **text** in sequence. These components are independent of other modules unless explicitly required by the target output.
- Installing components with unmet prerequisites (e.g., `install_print` without required dependencies) **voids the image** and ends the order, even if prior steps were valid.

**Applicability:**
- The trajectory confirms that `text_ready` can be delivered by installing glyph, font, and text in order, reusing the pre-existing `runtime_ready` from starting stock.
- The failure at `install_print` indicates that **some components (e.g., Print)** require prerequisites not present in this case (e.g., `layout_ready`, `export_ready`, or others not installed).

**Unresolved Cases:**
- The exact dependencies for `install_print` are unspecified in the rules. The evidence only confirms that a prerequisite was missing, but not which one.
- Alternative explanations: The Print component might depend on a component not installed (e.g., `layout` or `export`), or the task might have required a different installation order to avoid voiding the image.

**Preserved Alternatives:**
- Future tasks should prioritize installing only components explicitly required for `required_output` (e.g., `text_ready` here) and avoid speculative installations.
- If `print_ready` were required, the order would need to include its prerequisites first (e.g., `layout`, `export`, etc.).
</trajectory_skill>