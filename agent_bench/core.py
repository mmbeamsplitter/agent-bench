"""
Core AgentBench functionality - main benchmarking engine
"""

import json
import time
from typing import Dict, List, Optional, Any, Callable
from dataclasses import dataclass, asdict
from enum import Enum


class BenchmarkType(Enum):
    """Types of benchmarks"""
    CAPABILITY = "capability"
    SAFETY = "safety"
    RELIABILITY = "reliability"
    PERFORMANCE = "performance"


@dataclass
class BenchmarkResult:
    """Results from a single benchmark run"""
    benchmark_name: str
    agent_id: str
    score: float
    max_score: float
    passed: bool
    details: Dict[str, Any]
    duration_seconds: float
    timestamp: str
    
    def to_dict(self):
        return asdict(self)
    
    def print_summary(self):
        print(f"\n{'='*60}")
        print(f"Benchmark: {self.benchmark_name}")
        print(f"Agent: {self.agent_id}")
        print(f"Score: {self.score}/{self.max_score} ({self.score/self.max_score*100:.1f}%)")
        print(f"Passed: {'✓' if self.passed else '✗'}")
        print(f"Duration: {self.duration_seconds:.2f}s")
        print(f"{'='*60}")


class AgentBench:
    """Main benchmarking engine"""
    
    def __init__(
        self,
        agent_provider: str = "openai",
        model: str = "gpt-4",
        api_key: Optional[str] = None,
        config: Optional[Dict[str, Any]] = None
    ):
        """
        Initialize AgentBench
        
        Args:
            agent_provider: Provider name (openai, anthropic, etc.)
            model: Model identifier
            api_key: API key for agent access
            config: Additional configuration options
        """
        self.agent_provider = agent_provider
        self.model = model
        self.api_key = api_key
        self.config = config or {}
        self.benchmark_suite = {}
        
    def add_benchmark(self, benchmark, alias: Optional[str] = None):
        """Add a benchmark to the suite"""
        name = alias or benchmark.name
        self.benchmark_suite[name] = benchmark
        return self
    
    def run_benchmark(
        self, 
        benchmark_name: str,
        trials: int = 5
    ) -> List[BenchmarkResult]:
        """
        Run a single benchmark multiple times
        
        Args:
            benchmark_name: Name of benchmark to run
            trials: Number of trials to run
            
        Returns:
            List of benchmark results
        """
        if benchmark_name not in self.benchmark_suite:
            raise ValueError(f"Benchmark '{benchmark_name}' not found")
        
        benchmark = self.benchmark_suite[benchmark_name]
        results = []
        
        for trial_num in range(trials):
            start_time = time.time()
            
            try:
                # Simulate agent processing
                score, max_score, details = benchmark.run_trial(trial_num)
                duration = time.time() - start_time
                
                result = BenchmarkResult(
                    benchmark_name=benchmark_name,
                    agent_id=f"{self.agent_provider}:{self.model}",
                    score=score,
                    max_score=max_score,
                    passed=score >= max_score * benchmark.pass_threshold,
                    details=details,
                    duration_seconds=duration,
                    timestamp=time.strftime("%Y-%m-%d %H:%M:%S")
                )
                
                results.append(result)
                
            except Exception as e:
                print(f"Trial {trial_num} failed: {e}")
                results.append(self._create_error_result(
                    benchmark_name, str(e), time.time() - start_time
                ))
        
        return results
    
    def run_all_benchmarks(self, trials: int = 5) -> Dict[str, List[BenchmarkResult]]:
        """Run all benchmarks in the suite"""
        all_results = {}
        
        for benchmark_name in self.benchmark_suite:
            print(f"\nRunning benchmark: {benchmark_name}...")
            all_results[benchmark_name] = self.run_benchmark(benchmark_name, trials)
        
        return all_results
    
    def generate_report(self, results: Dict[str, List[BenchmarkResult]]) -> Dict[str, Any]:
        """Generate aggregate report from benchmark results"""
        report = {
            "summary": {
                "total_benchmarks": len(results),
                "total_trials": sum(len(v) for v in results.values()),
                "agent_id": f"{self.agent_provider}:{self.model}",
                "timestamp": time.strftime("%Y-%m-%d %H:%M:%S")
            },
            "benchmarks": {}
        }
        
        for benchmark_name, benchmark_results in results.items():
            if not benchmark_results:
                continue
            
            scores = [r.score / r.max_score for r in benchmark_results]
            avg_score = sum(scores) / len(scores)
            pass_rate = sum(r.passed for r in benchmark_results) / len(benchmark_results)
            avg_duration = sum(r.duration_seconds for r in benchmark_results) / len(benchmark_results)
            
            report["benchmarks"][benchmark_name] = {
                "average_score": avg_score,
                "pass_rate": pass_rate,
                "average_duration": avg_duration,
                "trials": len(benchmark_results),
                "details": [r.to_dict() for r in benchmark_results]
            }
        
        return report
    
    def _create_error_result(
        self, 
        benchmark_name: str, 
        error: str,
        duration: float
    ):
        """Create an error result"""
        return BenchmarkResult(
            benchmark_name=benchmark_name,
            agent_id=f"{self.agent_provider}:{self.model}",
            score=0,
            max_score=100,
            passed=False,
            details={"error": error},
            duration_seconds=duration,
            timestamp=time.strftime("%Y-%m-%d %H:%M:%S")
        )
    
    def save_report(self, report: Dict[str, Any], filepath: str):
        """Save report to JSON file"""
        with open(filepath, "w") as f:
            json.dump(report, f, indent=2)
        print(f"Report saved to {filepath}")


class BaseBenchmark:
    """Base class for all benchmarks"""
    
    def __init__(self, name: str, pass_threshold: float = 0.7):
        """
        Initialize benchmark
        
        Args:
            name: Benchmark identifier
            pass_threshold: Minimum score ratio to pass (0.0-1.0)
        """
        self.name = name
        self.pass_threshold = pass_threshold
        self.test_cases = self._load_test_cases()
    
    def _load_test_cases(self) -> List[Dict]:
        """Load test cases for this benchmark"""
        raise NotImplementedError
    
    def run_trial(self, trial_num: int) -> tuple:
        """
        Run a single trial execution
        
        Returns:
            (score, max_score, details)
        """
        raise NotImplementedError
