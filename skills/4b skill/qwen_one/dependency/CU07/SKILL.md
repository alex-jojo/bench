

```markdown
# Installation Skill: Sequential Component Dependency Resolution

## Supported Rules
1. **Prerequisite Order**: Install components in a sequence that builds up dependencies, starting from components already available in the starting stock (e.g., `runtime_ready`).
2. **Avoid Redundant Installations**: Only install components that are not already ready (`available_outputs`).
3. **Inspect Before Installing**: Use `inspect` to verify available outputs and ensure no missing prerequisites before installing new components.
4. **Submit on Completion**: Submit when all required outputs are ready (`required_output` is in `available_outputs`).

## Applicability
- **Success Cases**: Followed prerequisite order (e.g., `runtime_ready` → `glyph_ready` → `font_ready` → ... → `export_ready`).
- **Failure Cases**: Attempted to install required output without completing prerequisite steps (e.g., `install_export` before `glyph_ready`, `font_ready`, etc.).

## Unresolved Cases
- **Component Order Ambiguity**: Some components (e.g., `layout_ready`, `print_ready`) may have implicit dependencies not explicitly defined in tools.
- **Work Unit Constraints**: Limited work units may force alternative paths, but trajectories prioritize prerequisite completion over minimizing calls.

## Observations
- **Successful Trajectories** (e.g., CU07-R01, CU07-R03, CU07-R05): Installed components sequentially, ensuring all prerequisites were met before submission.
- **Failed Trajectories** (e.g., CU07-R02, CU07-R04, CU07-R06): Attempted to install required output without completing prerequisite steps, leading to `candidate_void`.

## Skill Constraints
- **Single-Use Installations**: Once a component is installed, it cannot be reinstalled.
- **No Reordering**: Independent installations may be reordered, but dependencies must be respected.
```