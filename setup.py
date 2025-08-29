from setuptools import setup, find_packages

setup(
    name="student_app",
    version="1.0.0",
    packages=find_packages(),
    py_modules=["main", "storage", "student"],
    entry_points={
        "console_scripts": [
            "student-app = main:menu",  
        ],
    },
)
