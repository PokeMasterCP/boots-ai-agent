# Calculator

A small infix expression evaluator. It exists as a sample project for the agent
in the parent directory to read, run, and modify.

## Usage

```sh
python3 main.py "3 + 7 * 2"
```

```json
{
  "expression": "3 + 7 * 2",
  "result": 17
}
```

Supports `+`, `-`, `*`, and `/` with standard operator precedence. Tokens must be
separated by spaces.

## Tests

```sh
python3 tests.py
```

## Layout

```
main.py             command-line entry point
pkg/calculator.py   the evaluator
pkg/render.py       JSON output formatting
tests.py            unit tests
```
