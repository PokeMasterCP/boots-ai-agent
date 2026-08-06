# Boots — an AI coding agent

A miniature coding agent, in the same shape as tools like Claude Code or Cursor.
You give it a task in plain English; it inspects a project, reads and writes
files, runs Python, and keeps going until it can answer you.

It runs on Google's Gemini API and gives the model four tools, all locked to a
single working directory.

Built as part of the [boot.dev](https://boot.dev) AI agent course.

## Requirements

- Python 3.13+
- [uv](https://docs.astral.sh/uv/)
- A Gemini API key ([free tier available](https://aistudio.google.com/apikey))

## Setup

```sh
cp .env.example .env
```

Then put your key in `.env`:

```
GEMINI_API_KEY=your-api-key-here
```

`.env` is gitignored. The program exits with a clear message if the key is missing.

## Usage

```sh
uv run main.py "how does the calculator handle operator precedence?"
```

Add `--verbose` to see token counts and every tool call with its result:

```sh
uv run main.py "fix the bug in the calculator" --verbose
```

The agent works inside the bundled `calculator/` directory — a small expression
evaluator that exists purely to give it something real to poke at.

## Example

```
$ uv run main.py "what files are in this project?"
 - Calling function: get_files_info

Final Response: The project contains main.py, tests.py, a README, and a pkg/
directory holding calculator.py and render.py.
```

## The agent loop

1. Your prompt is sent to Gemini along with a system prompt and the four tool schemas.
2. If the model replies with text, that's the answer and the program stops.
3. If it instead asks to call tools, each call runs locally and its result is
   appended to the conversation.
4. Go back to step 1 with the grown conversation.

This repeats up to `MAX_ITERATIONS` (20) times, so a confused model can't loop
forever.

## Tools available to the model

| Tool | What it does |
| --- | --- |
| `get_files_info` | List a directory's files with their sizes |
| `get_file_content` | Read a file, truncated at 10,000 characters |
| `run_python_file` | Execute a `.py` file with optional arguments, 30s timeout |
| `write_file` | Create or overwrite a file |

### Sandboxing

Every tool resolves its path against the working directory and refuses anything
that lands outside it, so `../../etc/passwd` is rejected rather than read. The
check compares resolved absolute paths against the boundary plus a path
separator — a plain `startswith` would wrongly accept a sibling directory like
`calculator_backup`.

This is a course project, not a hardened sandbox: the model can still overwrite
files inside the working directory and run arbitrary Python there. Point it at a
throwaway directory.

## Project layout

```
main.py                    the agent loop and Gemini calls
config.py                  system prompt and limits
call_function.py           tool registry and dispatch
functions/paths.py         shared working-directory boundary check
functions/*.py             the four tools, each with its Gemini schema
tests.py                   manual smoke test for run_python_file
calculator/                sample project for the agent to work on
```

## Running the smoke test

```sh
uv run tests.py
```

This exercises `run_python_file` directly — including the cases it should
refuse — and needs no API key.
