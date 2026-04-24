from setuptools import find_packages, setup

setup(
    name="roy-intern",
    version="0.1.0",
    description="One-shot CLI scaffold for grounded SMB website generation",
    package_dir={"": "src"},
    packages=find_packages(where="src"),
    install_requires=[
        "pydantic>=2.8.0",
        "python-dotenv>=1.0.1",
    ],
    extras_require={"dev": ["pytest>=8.3.0"]},
    entry_points={"console_scripts": ["roy-intern=roy_intern.cli:main"]},
)
