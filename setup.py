#!/usr/bin/env python3
"""
P=NP Consciousness Optimization - Validation Package
Independent verification package for patent validation
"""

from setuptools import setup, find_packages
import os

# Read README for long description
def read_readme():
    with open("README.md", "r", encoding="utf-8") as fh:
        return fh.read()

# Read requirements
def read_requirements():
    with open("requirements.txt", "r", encoding="utf-8") as fh:
        return [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="pnp-consciousness-validation",
    version="1.0.0",
    author="Michael Mataluni & Phani Veeranki",
    author_email="michael@bravetto.com",
    description="Independent validation package for P=NP consciousness optimization claims",
    long_description=read_readme(),
    long_description_content_type="text/markdown",
    url="https://github.com/mataluni-bravetto/pnp-validation",
    packages=find_packages(where="src"),
    package_dir={"": "src"},
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Science/Research",
        "Topic :: Scientific/Engineering :: Artificial Intelligence",
        "Topic :: Scientific/Engineering :: Mathematics",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=read_requirements(),
    extras_require={
        "dev": [
            "pytest>=6.2.0",
            "pytest-cov>=2.12.0",
            "black>=21.6.0",
            "flake8>=3.9.0",
            "mypy>=0.910",
        ],
        "docs": [
            "sphinx>=4.0.0",
            "sphinx-rtd-theme>=0.5.0",
        ],
        "reports": [
            "reportlab>=3.6.0",
            "weasyprint>=54.0",
            "jinja2>=3.0.0",
        ]
    },
    entry_points={
        "console_scripts": [
            "pnp-validate=validation.cli:main",
            "pnp-report=validation.report:main",
        ],
    },
    include_package_data=True,
    package_data={
        "": ["*.json", "*.yaml", "*.yml", "*.txt", "*.md"],
    },
    keywords=[
        "artificial-intelligence",
        "consciousness",
        "mathematical-optimization", 
        "p-vs-np",
        "patent-validation",
        "statistical-analysis",
        "performance-testing"
    ],
    project_urls={
        "Bug Reports": "https://github.com/mataluni-bravetto/pnp-validation/issues",
        "Source": "https://github.com/mataluni-bravetto/pnp-validation",
        "Documentation": "https://pnp-validation.readthedocs.io/",
    },
)
