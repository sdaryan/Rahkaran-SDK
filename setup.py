from pathlib import Path
from setuptools import setup, find_packages

repo = 'https://github.com/sdaryan/Rahkaran-SDK'
setup(
    name='rahkaran-sdk', version='1.1.0rc1',
    description='Python client for selected Rahkaran retail and logistics services',
    long_description=Path(__file__).with_name('README.md').read_text(encoding='utf-8'),
    long_description_content_type='text/markdown', author='Rahkaran SDK Contributors',
    url=repo, license='MIT', packages=find_packages(include=['rahkaran_sdk', 'rahkaran_sdk.*']),
    python_requires='>=3.8', install_requires=['requests>=2.28.0', 'pydantic>=2.0.0', 'python-dateutil>=2.8.2'],
    extras_require={'dev': ['pytest>=7', 'pytest-cov>=4', 'black>=23', 'flake8>=6', 'isort>=5', 'mypy>=1', 'sphinx>=6']},
    project_urls={'Issues': repo+'/issues', 'Documentation': repo+'#readme'},
)
