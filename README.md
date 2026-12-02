# LogSift

**A lightweight streaming log parser that clusters unstructured error logs into distinct root-cause categories using local embeddings.**

<!-- THE PROBLEM: 2-3 concrete lines on the annoying thing this removes. -->

## Example

<!-- A real command and its REAL pasted output. Run it first. -->

## Install

```bash
pip install -e ".[dev]"
```

## Usage

<!-- The 2-4 commands people actually need, one line each. -->

## How it works

- Streams log lines from a file or stdin to keep memory usage low.
- Sanitizes each entry by stripping timestamps, UUIDs, file paths, and other volatile tokens.
- Generates a local embedding for the cleaned message with a bundled lightweight transformer model.
- Incrementally clusters embeddings using hierarchical agglomerative clustering with a cosine distance threshold.
- Outputs a JSON report containing clusters, a representative log message per cluster, and occurrence counts.

## Limitations

<!-- Honest and short: what it does NOT do, known gaps. -->

## Development

```bash
pip install -e ".[dev]"
pytest -q
ruff check .
```

## License

MIT -- see [LICENSE](LICENSE).
