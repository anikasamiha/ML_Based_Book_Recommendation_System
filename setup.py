from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as f:
    long_description = f.read()

REPO_NAME = "ML Based Books Recommender/ System"
AUTHOR_USER_NAME = "ANIKA SAMIHA HOSSAIN"
SRC_REPO = "books_recommender"
LIST_OF_REQUIREMENTS = []


setup(
    name=SRC_REPO,
    version="0.0.1",
    author="ANIKA SAMIHA HOSSAIN",
    description="A small local packages for ML based books recommendations",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/anikasamiha/ML_Based_Book_Recommendation_System",
    author_email="samiha94prova@gmail.com",
    packages=find_packages(),
    python_requires=">=3.7",
    install_requires=LIST_OF_REQUIREMENTS
)
