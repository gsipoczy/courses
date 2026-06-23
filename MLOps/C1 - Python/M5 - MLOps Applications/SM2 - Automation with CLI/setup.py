from setuptools import setup, find_packages

with open('requirements.txt', 'r') as _f:
    requirements = [line for line in _f.read().split('\n')]

setup(
    name="packing",
    version="0.0.1",
    description="whatever",
    install_requires=requirements,
    entry_points=""",
    [console_scripts]
    packing=json_reader_click.main:main
    """,
    author="gsipoczy",
    author_email="gsipoczy@hotmail.com",
    packages=find_packages(),
)

# Then: > python setup.py develop