---
name: HT-ht01-h14
description: |
  Provisional skill: Qinglan on the H14 pattern
---

## Provisional skill: Qinglan on the H14 pattern

Choose **Qinglan Hotel** when `e` is true and all five other facts are false. **H14** confirms that exact pattern and rules out the other hotels for it.

Qinglan could be the default, or it could be an explicit branch that `e` can trigger on its own. H14 rules out an explicit Qinglan branch that needs another true fact alongside `e`. It does not establish that `e` is necessary, or that Qinglan still wins when other facts are true.

If an all-false case is confirmed, use it to distinguish the alternatives: Qinglan would establish it as the default; a different hotel would establish Qinglan as the branch triggered by `e` in H14.
