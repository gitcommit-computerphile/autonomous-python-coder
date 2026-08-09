# Assignment Coder

A single CrewAI agent that turns a plain-English coding assignment into a working Python solution, actually runs it in a Docker sandbox, and returns the code plus the real output.

## How it works

One agent, one task, no handoffs. The agent (running on Groq's Llama 3.3 70B) writes the solution and executes it itself via CrewAI's code interpreter before replying, so it can't just print code and claim it works. Execution is sandboxed in Docker.

No assignment given? It defaults to a Fibonacci example.

## Setup

Needs Python 3.10–3.13, [uv](https://docs.astral.sh/uv/), and Docker running.

```bash
pip install uv
crewai install
```

Add your key to `.env`:

```
GROQ_API_KEY=your_key_here
MODEL=groq/llama-3.3-70b-versatile
```

To use a different model, change `llm:` in `config/agents.yaml` and update `.env` accordingly.

## Running

```bash
crewai run
```

Or with your own assignment:

```bash
crewai run "check if a number is prime, test it on 2 through 50"
```