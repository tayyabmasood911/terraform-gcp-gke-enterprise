.PHONY: help fmt validate test init clean

help:
	@echo "Available commands:"
	@echo "  make init      - Initialize Terraform without a remote backend"
	@echo "  make fmt       - Check Terraform formatting recursively"
	@echo "  make validate  - Validate Terraform configuration"
	@echo "  make test      - Run pytest validation suite"
	@echo "  make clean     - Remove local Terraform and Python cache files"

init:
	terraform init -backend=false -input=false

fmt:
	terraform fmt -check -recursive

validate: init
	terraform validate

test:
	pytest -v

clean:
	rm -rf .terraform .pytest_cache __pycache__ tests/__pycache__
	find . -type f -name "*.pyc" -delete
