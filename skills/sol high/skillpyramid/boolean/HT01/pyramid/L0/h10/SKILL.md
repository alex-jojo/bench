---
name: HT-ht01-h10
description: |
  Provisional hotel-selection skill
---

## Provisional hotel-selection skill

**H10:** With `a, b, c, d, f` true and `e` false, rule out **Yunbo Hotel** for this exact pattern. Songting Hotel, Hechuan Hotel, and Qinglan Hotel all remain possible.

Only a condition that requires `e` can fail on this pattern. If the first condition does not require `e`, it wins; if it does, the second condition wins. The third condition and default cannot win on H10.

For future cases, keep both explanations open. If only `e` changes to true, the first condition wins, and Yunbo is possible only if it is assigned to that first condition and the condition required `e`. H10 does not establish that assignment or rule out Yunbo for other patterns.
