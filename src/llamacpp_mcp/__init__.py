from argparse import ArgumentParser
from pathlib import Path
import llama_cpp as llcpp
from fastmcp import FastMCP

from .models.smileyllama.tools import register_tools

parser = ArgumentParser()
parser.add_argument(
    "-i",
    "--input",
    required=True,
    help="Path to GGUF model",
)
args, extras = parser.parse_known_args()

parameters = {"n_gpu_layers": -1, "verbose": 0}
extra_kwargs = {k.strip("-"): int(v) for k, v in zip(extras[::2], extras[1::2])}
parameters.update(extra_kwargs)

# verbosity should be turned off for stdio transport
parameters.update({"verbose": 0})

llm = llcpp.Llama(model_path=str(Path(args.input).resolve()), **parameters)

mcp = FastMCP(
    "LlamaCPP MCP",
    instructions="Tools for executing local special purpose language models",
)
register_tools(mcp, llm)


def main() -> None:
    mcp.run(transport="stdio")
