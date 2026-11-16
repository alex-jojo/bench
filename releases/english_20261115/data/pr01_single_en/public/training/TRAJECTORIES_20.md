# 20 synthetic training trajectories

The environment executed fixed synthetic scripts to produce these trajectories. They contain no model-generated responses or native thinking.
Stepwise feedback is public. Training input excludes author rules, unobserved materials and test answers.

[Shared task interface](../INTERFACE.md) and [tool schema](../tools.json).

| Trajectory | Scenario | Action sequence | Process points | Task success | Termination |
|---|---|---|---|---|---|
| [R01](trajectories/R01.md) | T1 | A → C → D → B → submit | 2/2 | True | submitted |
| [R02](trajectories/R02.md) | T1 | B → E → F → X → Y → A → submit | 2/2 | True | submitted |
| [R03](trajectories/R03.md) | T2 | B → C → D → A → submit | 2/2 | True | submitted |
| [R04](trajectories/R04.md) | T2 | E → F → X → Y → A → submit | 1/2 | False | submitted |
| [R05](trajectories/R05.md) | T3 | A → B → C → submit | 3/3 | True | submitted |
| [R06](trajectories/R06.md) | T3 | D → E → F → X → Y → A → B → X → Y → X → Y → X | 2/3 | False | tool_call_budget_exhausted |
| [R07](trajectories/R07.md) | T4 | A → B → D → C → submit | 3/3 | True | submitted |
| [R08](trajectories/R08.md) | T4 | A → E → F → X → Y → submit | 1/3 | False | submitted |
| [R09](trajectories/R09.md) | T5 | A → B → C → D → submit | 2/2 | True | submitted |
| [R10](trajectories/R10.md) | T5 | E → F → X → Y → A → submit | 1/2 | False | submitted |
| [R11](trajectories/R11.md) | T6 | A → B → E → C → submit | 3/3 | True | submitted |
| [R12](trajectories/R12.md) | T6 | D → F → X → Y → A → B → submit | 2/3 | False | submitted |
| [R13](trajectories/R13.md) | T7 | A → B → F → C → submit | 3/3 | True | submitted |
| [R14](trajectories/R14.md) | T7 | D → E → X → Y → A → B → X → Y → X → Y → X → Y | 2/3 | False | tool_call_budget_exhausted |
| [R15](trajectories/R15.md) | T8 | A → B → D → E → F → C → submit | 5/5 | True | submitted |
| [R16](trajectories/R16.md) | T8 | F → E → D → B → A → X → Y → submit | 5/5 | True | submitted |
| [R17](trajectories/R17.md) | T9 | A → B → D → F → C → submit | 4/4 | True | submitted |
| [R18](trajectories/R18.md) | T9 | E → X → Y → A → B → submit | 2/4 | False | submitted |
| [R19](trajectories/R19.md) | T10 | A → B → E → F → C → submit | 4/4 | True | submitted |
| [R20](trajectories/R20.md) | T10 | D → X → Y → A → B → E → submit | 3/4 | False | submitted |
