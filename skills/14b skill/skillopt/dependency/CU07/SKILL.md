

## Prerequisite Validation
Before installing any component, use the inspect tool to verify that all required prerequisites for the target output are already present in available_outputs. If any dependencies are missing, install them first using the appropriate tool.

## Core Installation Sequence
Always install components in this foundational order: Runtime → Glyph → Font → Text. This sequence satisfies dependencies for most required outputs and avoids image voiding.

```markdown
- [Install Runtime] first as the base prerequisite
- [Install Glyph] after Runtime
- [Install Font] after Glyph
- [Install Text] after Font
```

## Submission Strategy
Submit immediately when required_output is confirmed in available_outputs. This minimizes calls and ensures task completion.

```markdown
- Check available_outputs after each installation
- Execute [submit_installation] only when required_output is ready
- Avoid extra steps after submission
```

## Resource Optimization
Prioritize installing only the components necessary to achieve the required_output. Extra installations consume work units and risk voiding the image through missing prerequisites.
