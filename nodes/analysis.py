import os
from dotenv import load_dotenv
from langchain_huggingface import ChatHuggingFace, HuggingFaceEndpoint
from models import AgentState, Candidate,ScoreCard
from prompts import SAUDI_PROMPT, INDIA_PROMPT, GENERIC_PROMPT


load_dotenv()
from langchain_groq import ChatGroq

# LLM
model = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature = 0.2,
    timeout=60,        # a hung call fails instead of hanging forever
    max_retries=4,     # retries 429s/timeouts with backoff
    
)

model8B = ChatGroq(
    model="openai/gpt-oss-20b",
    temperature = 0.2,
    timeout=60,        # a hung call fails instead of hanging forever
    max_retries=4,     # retries 429s/timeouts with backoff
)

# llm = HuggingFaceEndpoint(
#     # repo_id="meta-llama/Meta-Llama-3.1-8B-Instruct",  
#     # repo_id = "Qwen/Qwen2.5-32B-Instruct",
#     repo_id="deepseek-ai/DeepSeek-V3.2",
#     huggingfacehub_api_token=os.getenv("HF_TOKEN"),
#     # repo_id="meta-llama/Llama-3.3-70B-Instruct",
#     temperature=0.7,         
# )
# model = ChatHuggingFace(llm=llm)
# llm2 = HuggingFaceEndpoint(
#     # repo_id="meta-llama/Llama-3.3-70B-Instruct",  
#     # repo_id = "Qwen/Qwen2.5-32B-Instruct",
#     # repo_id="deepseek-ai/DeepSeek-V3.2",
#     huggingfacehub_api_token=os.getenv("HF_TOKEN"),
#     repo_id="meta-llama/Meta-Llama-3.1-8B-Instruct",
#     temperature=0.7,         
# )
# model8B = ChatHuggingFace(llm=llm2)




def safe_text(text, limit: int) -> str:
    return (text or "").strip()[:limit]



async def get_reasoning(candidate: Candidate, scorecard: ScoreCard, region: str, mode: str) -> str:
    if mode == "specialized":
        prompt_template = SAUDI_PROMPT if region == "saudi" else INDIA_PROMPT
    else:
        prompt_template = GENERIC_PROMPT
 
    prompt = prompt_template.format(
        name=safe_text(candidate.name, 100),
        experience=safe_text(candidate.experience, 1500),
        signals=scorecard.signals,
        score = scorecard.score
    )
 
    response = await model.ainvoke(prompt)
    return response.content

import json
import ast

def parse_model_output(raw: str):
    raw = raw.strip()
    try:
        return json.loads(raw)          # try strict JSON first
    except json.JSONDecodeError:
        try:
            return ast.literal_eval(raw)  # fallback: Python literal syntax
        except (ValueError, SyntaxError) as e:
            raise ValueError(f"Could not parse model output: {raw}") from e
        
