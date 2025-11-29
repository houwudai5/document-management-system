from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    requirements = [line.strip() for line in fh if line.strip() and not line.startswith("#")]

setup(
    name="smart-file-manager",
    version="1.0.0",
    author="智能文件管理团队",
    author_email="team@smartfm.com",
    description="一个基于AI的智能文件管理系统，支持自动分类、云端同步等功能",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/smart-file-manager",
    packages=find_packages(where="app"),
    package_dir={"": "app"},
    classifiers=[
        "Development Status :: 3 - Alpha",
        "Intended Audience :: End Users/Desktop",
        "Topic :: Utilities",
        "License :: OSI Approved :: MIT License",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.8",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
    ],
    python_requires=">=3.8",
    install_requires=requirements,
    entry_points={
        "console_scripts": [
            "smart-fm=app.cli:main",
        ],
    },
    include_package_data=True,
    zip_safe=False,
)
