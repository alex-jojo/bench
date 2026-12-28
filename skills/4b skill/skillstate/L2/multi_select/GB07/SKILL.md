# Packing Policy

- **a** — Always include.

- **b** — Always include.

- **c** — Include if birthday is true. Skip if birthday is false.

- **d** — Always include.

- **e** — When gift_wrap is true, Include e (Decorative ribbon). When gift_wrap is false, Skip e (Decorative ribbon). Unresolved — The counterexample in GB07-011 (gift_wrap false, e packed) contradicts the conditional rule, but the majority of cases where gift_wrap is true consistently include e. The policy may allow exceptions, but the simplest rule is conditional on gift_wrap.

- **f** — Always include. Include if courier is true. Skip if courier is false.

- **x** — Include if member is true. Skip if member is false.

- **y** — Always skip.
