from __future__ import annotations
from dataclasses import dataclass

def _get(o,n,d=None): return o.get(n,d) if isinstance(o,dict) else getattr(o,n,d)
def _text(v): return str(getattr(v,"value",v))

@dataclass(frozen=True)
class CognitiveContext:
    objective:str; intent:str; risk:str; required_capabilities:tuple[str,...]
    constraints:tuple[str,...]; memory_context:tuple[str,...]; knowledge_context:tuple[str,...]
@dataclass(frozen=True)
class CognitiveExecutionPlan:
    agents:tuple[str,...]; mentalities:tuple[str,...]; capabilities:tuple[str,...]
    security_required:bool; verification_required:bool

class CognitiveContextBuilder:
    def build(self,compiled_intent,*,memory_hits=(),knowledge_hits=()):
        objective=str(_get(compiled_intent,"objective","")).strip()
        if not objective: raise ValueError("compiled intent has no objective")
        return CognitiveContext(
            objective,str(_get(compiled_intent,"intent","execute_objective")),
            _text(_get(compiled_intent,"risk","SAFE")),
            tuple(str(x) for x in (_get(compiled_intent,"required_capabilities",()) or ())),
            tuple(str(x) for x in (_get(compiled_intent,"constraints",()) or ())),
            tuple(str(_get(x,"content",x)) for x in memory_hits),
            tuple(str(x) for x in knowledge_hits),
        )

class CognitivePlanner:
    def plan(self,c:CognitiveContext)->CognitiveExecutionPlan:
        agents=["planner"]; minds=["planning","analytical"]; caps=list(dict.fromkeys(c.required_capabilities))
        s=set(caps)
        if {"code","repository","filesystem.execute","testing"} & s:
            agents.append("code"); minds.append("engineering")
        if {"memory","knowledge","drive"} & s:
            agents.append("general"); minds.append("research")
        if "documents" in s: agents.append("documents")
        agents.append("verifier"); minds += ["skeptical","verification"]
        secure=c.risk.upper() in {"SENSITIVE","DESTRUCTIVE"} or bool({"filesystem.execute","repository.write","external_publish"} & s)
        return CognitiveExecutionPlan(tuple(dict.fromkeys(agents)),tuple(dict.fromkeys(minds)),
                                      tuple(caps),secure,True)
