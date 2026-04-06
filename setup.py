from setuptools import setup, find_packages

with open('requirements.txt') as f:
    required = f.read().splitlines()



setup(
    name='mlops',
    packages=find_packages(),
    install_requires=required,
    description='A package for MLOps tools and utilities',
    author='keyvan',
)