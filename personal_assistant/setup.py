from setuptools import setup, find_packages

setup(
    name="personal-assistant",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "python-telegram-bot==22.7",
        "python-dotenv==1.0.1",
        "openai==2.30.0",
        "aiocron==2.1",
        "schedule==1.2.2",
    ],
    entry_points={
        "console_scripts": ["personal-assistant=src.personal_assistant_main:main"]
    },
)
