from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="rahkaran-sdk",
    version="1.0.0",
    description="🚀 SDK حرفه‌ای برای سیستم ERP راهکاران | Professional SDK for Rahkaran ERP System",
    long_description=long_description,
    long_description_content_type="text/markdown",
    author="Your Name",
    author_email="your.email@example.com",
    url="https://github.com/yourusername/rahkaran-sdk",
    license="MIT",
    packages=find_packages(),
    install_requires=[
        "requests>=2.28.0",
        "pydantic>=2.0.0",
        "python-dateutil>=2.8.2",
    ],
    extras_require={
        "dev": [
            "pytest>=7.0",
            "pytest-cov>=4.0",
            "black>=23.0",
            "flake8>=6.0",
            "isort>=5.0",
            "mypy>=1.0",
            "sphinx>=6.0",
        ],
    },
    classifiers=[
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Development Status :: 5 - Production/Stable",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.8",
    keywords="rahkaran erp sdk python client api",
    project_urls={
        "Bug Reports": "https://github.com/yourusername/rahkaran-sdk/issues",
        "Documentation": "https://github.com/yourusername/rahkaran-sdk#readme",
        "Source Code": "https://github.com/yourusername/rahkaran-sdk",
    },
)
