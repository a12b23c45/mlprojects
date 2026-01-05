from setuptools import setup, find_packages


setup(
    name="mlproject",
    version="0.1",
    author="Aditya",
    author_email="aditya@example.com",
    packages=find_packages(),
    install_requires=[
        "numpy",
        "pandas",
        "scikit-learn"
    ]
)