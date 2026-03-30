"""Setup configuration for AgentBench"""

from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="agent-bench",
    version="0.1.0",
    author="AgentBench Team",
    author_email="dev@agentbench.io",
    description="AI Agent Benchmarking and Testing Framework",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mmbeamsplitter/agent-bench",
    packages=find_packages(),
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Testing",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=[
        "numpy>=1.21.0",
        "matplotlib>=3.5.0",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0.0",
            "pytest-cov>=3.0.0",
            "black>=22.0.0",
            "mypy>=0.950",
        ],
        "web": [
            "beautifulsoup4>=4.11.0",
            "selenium>=4.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "agent-bench=agent_bench.cli:main",
        ],
    },
)
