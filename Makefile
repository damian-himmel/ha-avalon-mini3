.PHONY: dev test deploy

VENV := .venv

$(VENV)/bin/pytest: requirements_test.txt
	uv venv --quiet --allow-existing --python 3.14 $(VENV)
	uv pip install --quiet --python $(VENV) -r requirements_test.txt
	touch $@

dev:
	@echo "No dev server: copy custom_components/avalon_mini3 into a Home Assistant config and restart it." >&2
	@exit 1

# The integration has no runtime requirements (manifest.json), so there is nothing to audit.
test: $(VENV)/bin/pytest
	$(VENV)/bin/ruff format --check .
	$(VENV)/bin/ruff check .
	$(VENV)/bin/pytest -q

deploy:
	@echo "Release: raise the version in manifest.json and pyproject.toml, tag vX.Y.Z and publish a GitHub release; the Marketplace (HACS before Home Assistant 2026.11) picks it up." >&2
	@exit 1
