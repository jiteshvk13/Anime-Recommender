from setuptools import setup, find_packages

with open("requirements.txt") as f:
    requirements = f.read().splitlines()

setup(
    name="Anime Recommender System Project",
    version="0.1",
    author="Jitesh",
    packages=find_packages(),
    install_requires=requirements,
)
