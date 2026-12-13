from models import AgentState, ScoreCard, Candidate
from nodes.analysis import get_reasoning
from langgraph.types import Send
from tag_scores import SAUDI_TAG_SCORES, INDIA_TAG_SCORES



def score_candidate(candidate: Candidate, region: str, tag_rules: list) -> ScoreCard:
    """Pure scoring logic for one candidate — no LLM call, no state mutation."""
    # Generic mode uses dynamic rules from LLM
    if tag_rules:
        tag_map = {
            rule["tag"]: (rule["label"], rule["weight"])
            for rule in tag_rules
        }
    else:
        # Specialized mode fallback
        tag_map = SAUDI_TAG_SCORES if region == "saudi" else INDIA_TAG_SCORES
 
    score   = 0.0
    signals = []
 
    for tag, (label, points) in tag_map.items():
        if tag in candidate.tags:
            score   += points
            signals.append(f"{label} (+{points})")
 
    max_possible = sum(pts for _, pts in tag_map.values()) 
    score   = round((score / max_possible) * 10, 2)  # rounded score
    fit          = "strong" if score >= 6 else "moderate" if score >= 3 else "weak"
 
    return ScoreCard(
        candidate=candidate,
        name=candidate.name,
        linkedin_url=candidate.linkedin_url,
        region=region,
        score=score,
        signals=signals,
        llm_reasoning="",
        fit=fit,
    )


def fan_out_to_scoring(state: AgentState):
    # loops above func as per no. of candidates
    return [Send("score_one", {"sc_card": score_card,"mode":state.mode,"region":state.region})
        for score_card in score_all_candidates(state)]

# fan_out_scoring calls this to return sorted candidates card
def score_all_candidates(state: AgentState):
    sc_card =[]
    for c in state.candidates:
        card = score_candidate(c, state.region, state.tag_rules)
        sc_card.append(card)
    sor_card = sorted(sc_card,key=lambda x:x.score,reverse=True)[:5]
    return sor_card

async def score_one_node(payload: dict) -> dict:
    sc_card = payload["sc_card"]
    mode = payload['mode']
    region = payload['region']
    sc_card.llm_reasoning = await get_reasoning(
        sc_card.candidate, sc_card, region, mode
    )
    return {"scored_candidates": [sc_card]} 