

always pack(a)
always pack(b)
always pack(d)
if birthday then pack(c)
if gift_wrap then pack(e)
if courier then pack(f)
seal() -> when box contains exactly one unit of every required item and no others

pack(d) -> always required
pack(e) -> required when gift_wrap is true
pack(f) -> required when courier is true

Seal only when box contains exactly one unit of every required item and no other items. Any extra items in the box after sealing results in task failure regardless of step rewards.

If any item is packed not required by attributes, it is invalid
If required item is missing from sealed box, task fails
Seal must occur only when box contains exactly required items with no extras
