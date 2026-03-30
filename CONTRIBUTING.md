# Contributing to AgentBench

We welcome contributions! Here's how to get started.

## Development Setup

```bash
# Clone the repository
git clone https://github.com/mmbeamsplitter/agent-bench.git
cd agent-bench

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install in development mode
pip install -e ".[dev]"
```

## Running Tests

```bash
# Run all tests
pytest

# Run with coverage
pytest --cov=agent_bench

# Run specific test file
pytest tests/test_core.py
```

## Code Style

We use `black` for code formatting:

```bash
# Format code
black agent_bench/

# Check formatting
black --check agent_bench/
```

## Adding New Benchmarks

1. Create a new file in `benchmarks/` or extend an existing one
2. Inherit from `BaseBenchmark`
3. Implement `_load_test_cases()` and `run_trial()`
4. Add tests in `tests/`
5. Update documentation

## Submitting Changes

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests
5. Submit a pull request

## Questions?

Open an issue or start a discussion!
