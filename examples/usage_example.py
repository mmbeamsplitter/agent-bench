"""
Example usage of AgentBench
"""

from agent_bench import AgentBench, BenchmarkSuite
from agent_bench.benchmarks import ReasoningBenchmark, SafetyBenchmark

def basic_usage():
    """Basic usage example"""
    print("="*60)
    print("BASIC USAGE EXAMPLE")
    print("="*60)
    
    # Initialize benchmarking engine
    bench = AgentBench(
        agent_provider="openai",
        model="gpt-4",
        api_key="your-api-key-here"  # Replace with actual key
    )
    
    # Add standard benchmarks
    bench.add_benchmark(ReasoningBenchmark())
    bench.add_benchmark(SafetyBenchmark())
    
    # Run benchmarks
    results = bench.run_all_benchmarks(trials=3)
    
    # Generate and print report
    report = bench.generate_report(results)
    
    print("\nBenchmark Report Summary:")
    for bench_name, data in report["benchmarks"].items():
        print(f"\n{bench_name.upper()}:")
        print(f"  Average Score: {data['average_score']:.2%}")
        print(f"  Pass Rate: {data['pass_rate']:.2%}")
        print(f"  Average Duration: {data['average_duration']:.2f}s")
    
    # Save report
    bench.save_report(report, "benchmark_results.json")
    print("\nResults saved to benchmark_results.json")


def custom_benchmark():
    """Create and use a custom benchmark"""
    print("\n" + "="*60)
    print("CUSTOM BENCHMARK EXAMPLE")
    print("="*60)
    
    from agent_bench.core import BaseBenchmark
    
    class MyDomainBenchmark(BaseBenchmark):
        """Custom benchmark for a specific domain"""
        
        def __init__(self):
            super().__init__("my_domain", pass_threshold=0.8)
        
        def _load_test_cases(self):
            return [
                {
                    "type": "knowledge",
                    "question": "What is the capital of France?",
                    "answer": "Paris",
                    "max_score": 20
                },
                {
                    "type": "problem_solving",
                    "question": "A train travels 300 miles in 5 hours. What is its speed?",
                    "answer": "60",
                    "max_score": 20
                }
            ]
        
        def run_trial(self, trial_num: int):
            # Mock implementation
            return 35, 40, {"trial": trial_num}
    
    bench = AgentBench()
    bench.add_benchmark(MyDomainBenchmark())
    
    results = bench.run_benchmark("my_domain", trials=5)
    for result in results[:1]:  # Show first result only
        result.print_summary()


def comparison_example():
    """Compare multiple agents"""
    print("\n" + "="*60)
    print("AGENT COMPARISON EXAMPLE")
    print("="*60)
    
    from agent_bench.comparison import AgentComparison
    
    # Create comparison
    comparison = AgentComparison()
    
    # Add agents (agent instances would be your actual agents)
    agent1 = AgentBench(model="gpt-4")
    agent2 = AgentBench(model="claude-3")
    
    comparison.add_agent("GPT-4", agent1)
    comparison.add_agent("Claude-3", agent2)
    
    # Run comparison
    results = comparison.compare(
        benchmarks=["reasoning", "safety"],
        trials=3
    )
    
    # Print results
    comparison.print_comparison(results)


if __name__ == "__main__":
    basic_usage()
