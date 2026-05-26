from setuptools import setup, find_packages

setup(
    name="pyagent-glossary-bot",
    version="1.0.0",
    description="Technical glossary builder that extracts domain terminology from codebases and documentation into a searchable knowledge base",
    long_description=open("README.md").read(),
    long_description_content_type="text/markdown",
    author="PyAgent Team",
    author_email="pyagent@users.noreply.github.com",
    url="https://github.com/everything-is-oke/pyagent-glossary-bot",
    packages=find_packages(),
    python_requires=">=3.9",
    entry_points={
        "console_scripts": [
            "glossary-bot=glossary_bot.cli:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Quality Assurance",
        "Topic :: Software Development :: Testing",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    keywords="ai agent glossary bot development tools",
)
