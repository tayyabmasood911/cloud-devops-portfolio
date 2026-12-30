.PHONY: test validate lint

test:
	pytest tests/test_validation.py -v

validate:
	python -c "import xml.etree.ElementTree as ET; ET.parse('docs/architecture.svg'); print('SVG valid')"
	python -c "import pathlib; assert pathlib.Path('README.md').is_file(); assert not pathlib.Path('showcase-projects/cloud-devops-cicd-blueprint').exists(); print('Structure valid')"

lint: validate
