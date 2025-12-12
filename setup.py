from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="retail-sales-dashboard",
    version="1.0.0",
    author="Mukul Mhatre",
    author_email="mukul.mhatre@example.com",
    description="Modular retail sales analytics dashboard",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/vkiller28/retail-sales-dashboard",
    packages=find_packages(),
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Topic :: Scientific/Engineering :: Visualization",
        "Topic :: Office/Business :: Financial",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    include_package_data=True,
    entry_points={
        "console_scripts": [
            "run-dashboard=app:main",
        ],
    },
)



