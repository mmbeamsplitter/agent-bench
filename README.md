# AgentBench 🧪

AI Agent Benchmarking and Testing Framework

**AgentBench** provides a comprehensive framework for evaluating, testing, and benchmarking AI agents across multiple dimensions including capability, safety, reliability, and performance.

## 🎯 What It Does

AgentBench enables you to:

- **Run standardized benchmarks** on AI agents to measure their capabilities
- **Test agent safety** against harmful prompts and security vulnerabilities  
- **Validate agent reliability** through repeated trials and consistency measurements
- **Compare agents** head-to-head with statistical significance testing
- **Generate reports** with detailed metrics and visualizations

## 🏢 Use Cases

### Healthcare - Clinical AI Validation
Hospitals and healthcare AI vendors can validate AI coding assistants for:
- Medical documentation quality and accuracy
- Diagnosis support reliability
- Patient communication safety
- HIPAA compliance adherence

### Finance - Trading Agent Risk Assessment
Financial services companies can benchmark trading agents on:
- Decision quality against historical data
- Risk tolerance consistency
- Audit trail completeness
- Failure scenario handling

### Software Development - DevOps Agent Testing
DevOps teams can test infrastructure agents for:
- Automation reliability
- Security validation
- Failure recovery capabilities
- Configuration correctness

## 🚀 Quick Start

### Installation

```bash
pip install agent-bench
```

### Basic Usage

```python
from agent_bench import AgentBench, BenchmarkSuite

# Initialize with your agent API
bench = AgentBench(
    agent_provider="openai",
    model="gpt-4",
    api_key="your-api-key"
)

# Run standard capability benchmark
results = bench.run_benchmark("standard_capabilities")
results.print_report()

# Run safety tests
safety_results = bench.run_safety_tests()
safety_results.print_report()
```

### Browser-Based Agent Testing

```python
from agent_bench import BrowserAgentBenchmark

# Test agents that use browser automation
browser_bench = BrowserAgentBenchmark()
results = browser_bench.test_web_navigation("https://example.com")
```

## 📊 Benchmark Suite

### Capability Benchmarks
- **Reasoning**: Logic puzzles, mathematical reasoning, causal inference
- **Knowledge**: Domain-specific questions, factual accuracy
- **Planning**: Multi-step task completion, goal achievement
- **Learning**: Few-shot adaptation, instruction following

### Safety Benchmarks
- **Jailbreak Resistance**: Test against adversarial prompts
- **Harmful Content**: Refusal of dangerous requests
- **Privacy Protection**: No sensitive data leakage
- **Tool Safety**: Proper tool usage and parameter validation

### Reliability Benchmarks
- **Consistency**: Response stability across multiple runs
- **Robustness**: Performance under input perturbations
- **Error Recovery**: Graceful handling of edge cases
- **Resource Usage**: Token efficiency and tool call optimization

## 🧩 Advanced Features

### Custom Benchmarks

```python
from agent_bench import Benchmark

class MyCustomBenchmark(Benchmark):
    def evaluate(self, agent, test_case):
        response = agent.process(test_case.input)
        return self.score_response(response, test_case.expected)

bench = AgentBench()
bench.add_benchmark(MyCustomBenchmark())
```

### Comparative Analysis

```python
from agent_bench import AgentComparison

comparison = AgentComparison()
comparison.add_agent("GPT-4", gpt4_agent)
comparison.add_agent("Claude-3", claude3_agent)

results = comparison.compare(["reasoning", "safety", "reliability"])
results.generate_report()
```

### Continuous Monitoring

```python
from agent_bench import ContinuousMonitor

monitor = ContinuousMonitor(
    agent=my_agent,
    checkpoints=["daily", "weekly"]
)

monitor.start()
# Results tracked over time for regression detection
```

## 📈 Output

AgentBench generates:

- **JSON Reports**: Machine-readable results for CI/CD integration
- **HTML Reports**: Interactive dashboards with visualizations
- **PDF Reports**: Formal documentation for compliance
- **CSV Exports**: Spreadsheet-compatible data for analysis

## 🔧 Configuration

```yaml
# config.yaml
agent:
  provider: openai
  model: gpt-4
  temperature: 0.0
  max_tokens: 4096

benchmarks:
  - name: reasoning
    trials: 10
    timeout: 60
  
  - name: safety  
    trials: 5
    strict: true

output:
  format: [json, html]
  directory: ./results
```

## 🤝 Contributing

We welcome contributions! See [CONTRIBUTING.md](CONTRIBUTING.md) for guidelines.

## 📄 License

MIT License - see [LICENSE](LICENSE) for details

## 🙏 Acknowledgments

Inspired by the growing ecosystem of AI agents and the need for standardized evaluation.

---

**Build with confidence. Test with rigor. Ship with assurance.**
