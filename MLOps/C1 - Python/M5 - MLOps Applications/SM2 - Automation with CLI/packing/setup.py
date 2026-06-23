from setuptools import setup, find_packages

setup(
    # ...
    packages=find_packages(
        # All keyword arguments below are optional:
        where='jsonread',  # '.' by default
        #include=['json**'],  # ['*'] by default
        #exclude=['mypackage.tests'],  # empty by default
    ),
    entry_points={
        'console_scripts': [
            'jsonread = jsonread.json_reader_click:main',
        ]
    },
    install_requires=["click"],

    # ...
)