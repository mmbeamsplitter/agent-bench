# Quick Start Guide

Get up and running with AgentBench in 5 minutes.

## Installation

```bash
pip install agent-bench
```

## Run Your First Benchmark

```python
from agent_bench import AgentBench, BenchmarkSuite

# Initialize
bench = AgentBench(
    agent_provider="openai",
    model="gpt-4",
    api_key="your-api-key"
)

# Run standard benchmarks
bench.add_benchmark(BenchmarkSuite.get_standard_suite())

# Execute
results = bench.run_all_benchmarks(trials=5)

# View results
report = bench.generate_report(results)
print(report)
```

## That's It!

Your agents are now benchmarked! See the [README](README.md) for more details.
