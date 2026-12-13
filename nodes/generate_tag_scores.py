import json, os
from models import AgentState
from nodes.analysis import model,parse_model_output

TAG_SCORES_PROMPT = """
You are an expert recruiter designing an automated candidate scoring system.

Convert this Job Description into structured scoring rules.

Return ONLY valid JSON (no explanation, no markdown):

{{
  "rules": [
    {{
      "tag": "unique_tag_name",
      "label": "Human readable label",
      "weight": 1-5,
      "match_type": "keyword | location | semantic",
      "keywords": ["list", "of", "relevant", "terms"]
    }}
  ]
}}

Rules:
- 5 to 8 total rules
- weight must be 1-5
- tag must be short snake_case
- Prefer keyword match_type when possible
- Include location, experience, skills, and cultural signals

Job Description:
{jd}

JSON only:
"""

def generate_tag_scores(state: AgentState) -> AgentState:
    prompt = TAG_SCORES_PROMPT.format(jd=state.jd[:2500])
    response = model.invoke(prompt)
    raw = response.content.strip()
    
    try:
        data =parse_model_output(raw)  
        print(data) # checkin
        state.tag_rules = data.get("rules", [])
    except Exception:
        # Safe fallback
        state.tag_rules = [
            {"tag": "relevant_experience", "label": "Relevant experience", "weight": 5, "match_type": "keyword", "keywords": ["experience", "worked", "led"]},
            {"tag": "location_match",      "label": "Location match",      "weight": 3, "match_type": "location", "keywords": ["india", "usa", "uk"]},
        ]
    return state