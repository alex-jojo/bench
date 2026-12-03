---
name: HT-ht01-h06
description: |
  Provisional hotel-selection skill
---

## Provisional hotel-selection skill

- **H06:** With `a, b, c, e, f` true and only `d` false, rule out **Hechuan Hotel** for that exact pattern. **Songting Hotel**, **Yunbo Hotel**, and **Qinglan Hotel** are all still possible; none was confirmed.
- **Only the first two branches could have won in H06.** The first wins unless `d = false` blocks it. If it does, the second condition contains only true facts and wins. H06 does not distinguish these explanations or establish where Hechuan is assigned.
- Reuse the exclusion for the same fact pattern, not for early arrivals in general. A matched case with only `d` flipped that confirms Hechuan would show that Hechuan is the first branch and that `d = false` blocked it in H06.
