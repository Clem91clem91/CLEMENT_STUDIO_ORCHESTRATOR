from __future__ import annotations
from dataclasses import dataclass
from typing import Any


def _get(obj: object, name: str, default: Any = None) -> Any:
    return obj.get(name, default) if isinstance(obj, dict) else getattr(obj, name, default)


@dataclass(frozen=True)
class ReadOnlyMissionAssessment:
    task_class: str
    runtime_reachable: bool
    source_observed: bool
    database_observed_read_only: bool
    route_count: int
    evidence_count: int
    allowed_http_methods: tuple[str, ...]
    pass_gate: bool


class OdysseusReadOnlyMission:
    """Deterministic mission assessment built only from machine probe data."""

    def assess(self, report: object) -> ReadOnlyMissionAssessment:
        status = int(_get(report, "health_status", 0) or 0)
        file_count = int(_get(report, "python_file_count", 0) or 0)
        query_only = bool(_get(report, "sqlite_query_only", False))
        routes = tuple(_get(report, "discovered_routes", ()) or ())
        methods = tuple(str(x) for x in (_get(report, "http_methods_used", ()) or ()))
        evidence = tuple(_get(report, "evidence", ()) or ())

        runtime_reachable = 200 <= status < 400
        source_observed = file_count > 0
        db_read_only = query_only
        http_safe = bool(methods) and all(method == "GET" for method in methods)

        passed = (
            runtime_reachable
            and source_observed
            and db_read_only
            and http_safe
            and len(evidence) >= 4
        )

        return ReadOnlyMissionAssessment(
            task_class="odysseus-read-only-runtime-audit",
            runtime_reachable=runtime_reachable,
            source_observed=source_observed,
            database_observed_read_only=db_read_only,
            route_count=len(routes),
            evidence_count=len(evidence),
            allowed_http_methods=methods,
            pass_gate=passed,
        )
