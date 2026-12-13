# ========================= PROMPTS =========================

SAUDI_PROMPT = """
You are a senior recruiter hiring for a role in Riyadh, Saudi Arabia.
Your goal:
- Provide a concise and professional overall reasoning for the candidate’s score
- Treat the given score as final and correct
- Do NOT question or contradict the score
- Highlight the candidate’s strengths and positive aspects from their experience
- If the experience appears limited, focus on the most relevant or promising parts

Candidate:
Name: {name}
Experience: {experience}

Score:
{score}/10

Respond with only 2-3 sentences of reasoning.
Keep the tone professional and balanced.
Do not include any labels or prefixes.
"""

INDIA_PROMPT = """
You are a senior recruiter hiring for a fast-growing startup role in India.

Your goal:
- Provide a concise and professional overall reasoning for the candidate’s score
- Treat the given score as final and correct
- Do NOT question or contradict the score
- Highlight the candidate’s strengths and positive aspects from their experience
- If the experience appears limited, focus on the most relevant or promising parts

Candidate:
Name: {name}
Experience: {experience}

Score:
{score}/10

Respond with only 2-3 sentences of reasoning.
Keep the tone professional and balanced.
Do not include any labels or prefixes.
"""

GENERIC_PROMPT = """
You are an expert recruiter evaluating a candidate.

Your goal:
- Provide a concise and professional overall reasoning for the candidate’s score
- Treat the given score as final and correct
- Do NOT question or contradict the score
- Highlight the candidate’s strengths and positive aspects from their experience
- If the experience appears limited, focus on the most relevant or promising parts

Candidate:
Name: {name}
Experience: {experience}

Score:
{score}/10

Respond with only 2-3 sentences of reasoning.
Keep the tone professional and balanced.
Do not include any labels or prefixes.
"""
# ... 

EXTRACTION_PROMPT = """
You are an expert LinkedIn recruiter. Extract the BEST search parameters for the Apify LinkedIn Profile Search actor from the Job Description.

Rules:
- search_query: 3–7 most important keywords (role + key technologies/skills). Keep it natural for LinkedIn search.
- skills: list of technical skills mentioned (will be added to search_query)
- locations: always exactly ["Saudi Arabia"] or ["India"]
- current_job_titles: 3–5 senior/relevant job titles (include variations)
- years_of_experience_ids: use these exact IDs based on JD:
   - "1" = Less than 1 year (fresher)
   - "2" = 1 to 2 years
   - "3" = 3 to 5 years
   - "4" = 6 to 10 years
   - "5" = More than 10 years
   → Return list with one ID, e.g. ["4"] for 6-10 years.
- seniority_level_ids: optional, use if JD clearly wants senior/lead/manager (common IDs: "2"=Senior, "3"=Lead, "4"=Manager, "5"=Director)

JD:
{jd}

Region: {region}

Respond with **only** valid JSON (no extra text, no markdown):
{{
  "search_query": "...",
  "locations": ["..."],
  "current_job_titles": ["...", "..."],
  "skills": ["...", "..."],
  "years_of_experience_ids": ["4"],
  "seniority_level_ids": ["2"]
}}
"""