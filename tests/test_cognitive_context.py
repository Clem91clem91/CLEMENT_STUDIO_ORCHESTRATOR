from dataclasses import dataclass
from clement_orchestrator_cognitive import *
@dataclass(frozen=True)
class I:
    objective:str="Analyse repo"; intent:str="execute_objective"; risk:str="SAFE"
    required_capabilities:tuple[str,...]=("repository","memory","verification")
    constraints:tuple[str,...]=("Windows 11",)
@dataclass(frozen=True)
class M: content:str="Known state"
def test_context_plan():
    c=CognitiveContextBuilder().build(I(),memory_hits=(M(),),knowledge_hits=("project USES repo",))
    p=CognitivePlanner().plan(c)
    assert {"planner","code","verifier"} <= set(p.agents)
    assert p.verification_required
