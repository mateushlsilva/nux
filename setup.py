from setuptools import setup, find_packages

setup(
    name="nux",
    version="0.1",
    packages=find_packages(),
    install_requires=[
        "annotated-types==0.7.0",
        "beautifulsoup4==4.13.5",
        "certifi==2025.8.3",
        "charset-normalizer==3.4.3",
        "diskcache==5.6.3",
        "filelock==3.19.1",
        "fsspec==2025.9.0",
        "hf-xet==1.1.9",
        "huggingface-hub==0.34.4",
        "idna==3.10",
        "Jinja2==3.1.6",
        "llama_cpp_python==0.3.16",
        "MarkupSafe==3.0.2",
        "numpy==2.3.2",
        "packaging==25.0",
        "pydantic==2.11.7",
        "pydantic-settings==2.10.1",
        "pydantic_core==2.33.2",
        "PyPDF2==3.0.1",
        "python-dotenv==1.1.1",
        "PyYAML==6.0.2",
        "requests==2.32.5",
        "soupsieve==2.8",
        "tqdm==4.67.1",
        "typing-inspection==0.4.1",
        "typing_extensions==4.15.0",
        "urllib3==2.5.0"
    ],
    entry_points={
        "console_scripts": [
            "nux = nux.main:main",  
        ],
    },
)
