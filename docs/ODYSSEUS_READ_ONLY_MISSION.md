# Odysseus Read-Only Mission v1.2

Consumes machine evidence from `OdysseusReadOnlyAdapter` and produces a deterministic
pass/fail assessment before the result enters the normal Verified Response layer.

A PASS requires:
- reachable runtime;
- observed Python source tree;
- SQLite query-only mode active;
- HTTP GET only;
- at least four evidence objects.
