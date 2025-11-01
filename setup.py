from setuptools import setup, find_packages

setup(
    name="prompt-builder",
    version="1.0.0",
    description="Interactive CLI tool for building AI prompts from reusable markdown components",
    author="Craig Sakuma",
    author_email="craig.sakuma@gmail.com",
    url="https://github.com/craigsakuma/prompt-builder",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "pyperclip>=1.8.0",
    ],
    entry_points={
        "console_scripts": [
            "prompt-builder=core.prompt_builder:main",
        ],
    },
    python_requires=">=3.6",
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Libraries :: Python Modules",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.6",
        "Programming Language :: Python :: 3.7",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    keywords="prompt engineering AI CLI tool markdown components",
)
