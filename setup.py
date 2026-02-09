import setuptools

with open("README.md", "r", encoding="utf-8") as readme_file:
    long_description = readme_file.read()

setuptools.setup(
    name="modern_control",
    version="0.0.1",
    author="Dylan James-Kavanaugh",
    author_email="djameskav@gmail.com",
    description="Package for modern control theory,"
                    "which can be used objectively for"
                    "robotics general, concept tests or "
                    "integration with hardware.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/mattdamon1868/modern_control",
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: Apache 2 License",
        "Operating System :: OS Independent",
    ],
    package_dir={"": "src"},
    packages=setuptools.find_packages(where="src"),
    python_requires=">=3.8",
)