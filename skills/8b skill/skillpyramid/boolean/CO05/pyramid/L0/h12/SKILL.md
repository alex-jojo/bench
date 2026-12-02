---
name: CO-co05-h12
description: |
  The observation shows that when the path includes a directory named `models`, the correct team is `@example/core`. This aligns with the example's feedback, confirming that the presence of `models` in the directory hierarchy maps to the core team.
---

The observation shows that when the path includes a directory named `models`, the correct team is `@example/core`. This aligns with the example's feedback, confirming that the presence of `models` in the directory hierarchy maps to the core team. 

**Skill:**  
If the path contains a directory component named `models`, assign to `@example/core`.  

**Unresolved Alternative:**  
The `models` directory could theoretically belong to another team (e.g., `@example/sdk-tooling` for generated code), but this example confirms it belongs to `@example/core`. Further observations are needed to rule out other possibilities.  

**Guidance:**  
Prioritize checking for `models` directories first, as they directly map to the core team in this context.
