from fastmcp import FastMCP
from llama_cpp import Llama

from .models import SmileyOptions


def register_tools(mcp: FastMCP, llm: Llama):
    @mcp.tool(enabled=True)
    def generate_smiles(options: SmileyOptions) -> str:
        "Calls SmileyLlama to generate a SMILES string within the specified parameters"

        system_txt = (
            "You love and excel at generating SMILES strings of drug-like molecules"
        )
        user_txt = options.stringify()
        prompt = f"### Instruction:\n{system_txt}\n\n### Input:\n{user_txt}\n\n### Response:\n"
        result = llm.create_completion(prompt=prompt, max_tokens=128, temperature=0.8)
        smiles = result["choices"][0]["text"]
        return smiles
