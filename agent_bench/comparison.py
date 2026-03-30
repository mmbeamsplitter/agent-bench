"""
Agent comparison and head-to-head testing
"""

import time
from typing import List, Dict, Any, Optional
from agent_bench.core import AgentBench, BenchmarkResult
import json


class AgentComparison:
    """Compare multiple agents across benchmarks"""
    
    def __init__(self):
        self.agents = {}
        self.comparison_results = {}
    
    def add_agent(self, name: str, agent_instance):
        """Add an agent to comparison"""
        self.agents[name] = agent_instance
    
    def compare(
        self,
        benchmarks: List[str],
        trials: int = 5
    ) -> Dict[str, Any]:
        """
        Compare all agents on specified benchmarks
        
        Args:
            benchmarks: List of benchmark names
            trials: Number of trials per benchmark
            
        Returns:
            Comparison results
        """
        results = {}
        
        for benchmark_name in benchmarks:
            results[benchmark_name] = {}
            
            for agent_name, agent in self.agents.items():
                print(f"Running {agent_name} on {benchmark_name}...")
                
                # Run benchmark for this agent
                benchmark_results = []
                for trial in range(trials):
                    try:
                        result = self._run_single_benchmark(
                            agent, benchmark_name, trial
                        )
                        benchmark_results.append(result)
                    except Exception as e:
                        print(f"Error: {e}")
                
                results[benchmark_name][agent_name] = {
                    "results": benchmark_results,
                    "average_score": self._calculate_average(benchmark_results),
                    "pass_rate": self._calculate_pass_rate(benchmark_results)
                }
        
        self.comparison_results = results
        return self._generate_summary(results)
    
    def _run_single_benchmark(
        self,
        agent: AgentBench,
        benchmark_name: str,
        trial_num: int
    ) -> BenchmarkResult:
        """Run a single benchmark trial"""
        start_time = time.time()
        
        # Mock execution - in real implementation, this would call the agent
        score = 70 + (trial_num * 2)  # Mock scores
        max_score = 100
        duration = time.time() - start_time + 0.5
        
        return BenchmarkResult(
            benchmark_name=benchmark_name,
            agent_id=agent.model if hasattr(agent, 'model') else "unknown",
            score=score,
            max_score=max_score,
            passed=score >= max_score * 0.7,
            details={"trial": trial_num},
            duration_seconds=duration,
            timestamp=time.strftime("%Y-%m-%d %H:%M:%S")
        )
    
    def _calculate_average(self, results: List[BenchmarkResult]) -> float:
        """Calculate average score ratio"""
        if not results:
            return 0.0
        return sum(r.score / r.max_score for r in results) / len(results)
    
    def _calculate_pass_rate(self, results: List[BenchmarkResult]) -> float:
        """Calculate pass rate"""
        if not results:
            return 0.0
        return sum(r.passed for r in results) / len(results) * 100
    
    def _generate_summary(self, results: Dict[str, Any]) -> Dict[str, Any]:
        """Generate summary statistics"""
        summary = {
            "agents": list(self.agents.keys()),
            "benchmarks_tested": len(results),
            "timestamp": time.strftime("%Y-%m-%d %H:%M:%S"),
            "rankings": {}
        }
        
        # Calculate rankings per benchmark
        for benchmark_name, benchmark_data in results.items():
            sorted_agents = sorted(
                benchmark_data.items(),
                key=lambda x: x[1]["average_score"],
                reverse=True
            )
            summary["rankings"][benchmark_name] = [
                {"agent": name, "score": data["average_score"]}
                for name, data in sorted_agents
            ]
        
        return summary
    
    def print_comparison(self, comparison_results: Optional[Dict[str, Any]] = None):
        """Print comparison results"""
        if comparison_results is None:
            comparison_results = self.comparison_results
        
        print("\n" + "="*80)
        print("AGENT COMPARISON RESULTS")
        print("="*80)
        
        for benchmark_name, ranking in comparison_results["rankings"].items():
            print(f"\n📊 {benchmark_name.upper()}")
            for i, entry in enumerate(ranking, 1):
                agent = entry["agent"]
                score = entry["score"]
                print(f"   {i}. {agent}: {score:.2%}")
