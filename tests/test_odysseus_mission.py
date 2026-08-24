from clement_orchestrator_cognitive.odysseus_mission import OdysseusReadOnlyMission


def test_read_only_mission_passes_on_machine_evidence():
    report = {
        "health_status": 200,
        "python_file_count": 42,
        "sqlite_query_only": True,
        "discovered_routes": ("/health", "/api/models"),
        "http_methods_used": ("GET",),
        "evidence": ("a", "b", "c", "d"),
    }
    result = OdysseusReadOnlyMission().assess(report)
    assert result.pass_gate is True


def test_read_only_mission_fails_if_write_method_appears():
    report = {
        "health_status": 200,
        "python_file_count": 42,
        "sqlite_query_only": True,
        "discovered_routes": ("/health",),
        "http_methods_used": ("GET", "POST"),
        "evidence": ("a", "b", "c", "d"),
    }
    assert OdysseusReadOnlyMission().assess(report).pass_gate is False
