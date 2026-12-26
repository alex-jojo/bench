---
name: state-prediction-r12-h10
description: |
  Skill Output with reused track relationship checking logic
---

### Skill Output

**Skill:**  
When a button with inspection pair $X$-$Y$ is pressed, it toggles the direct track between $X$ and $Y$. The relationship before the press is classified using the track relationship checker:

```text
[reuse skill: track-relationship-checker | when: pre-toggle evaluation | provides: direct/indirect/disconnected classification]
```

**Applicability:**  
This rule applies to all button presses in the instance, as evidenced by trajectory `H10`. For example:  
- Pressing **K1 (AB)** toggles the direct track $AB$. Before the press, $AB$ was absent (disconnected).  
- Pressing **K2 (CD)** toggles the direct track $CD$. Before the press, $CD$ was present (direct).  
- Pressing **K3 (BE)** toggles the direct track $BE$. Before the press, $BE$ was absent (disconnected).  

**Unresolved Cases:**  
- If the track $XY$ is absent but $X$ and $Y$ are indirectly connected (e.g., $X$-$A$-$Y$), the classification would be **indirect**. However, the trajectory does not include such cases, so this remains untested.  
- If the track $XY$ is present but other routes exist, the classification is still **direct** (as the button only toggles the direct track, not other routes).  

**Evidence:**  
Trajectory `H10` confirms that button presses toggle the direct track between the inspection pair, and the classification before the press depends on the presence of the direct track or alternative routes.
