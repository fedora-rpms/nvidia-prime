outdir ?= $(CURDIR)

# COPR passes the checkout directory as spec when the Spec File field is empty.
.PHONY: srpm
srpm:
	@set -eu; \
	spec_file="$(or $(spec),nvidia-prime.spec)"; \
	if [ -d "$$spec_file" ]; then \
	    spec_file="$$spec_file/nvidia-prime.spec"; \
	fi; \
	mkdir -p -- "$(outdir)"; \
	output_dir=$$(realpath -- "$(outdir)"); \
	rpmbuild -bs \
	    --define "_sourcedir $(CURDIR)" \
	    --define "_srcrpmdir $$output_dir" \
	    "$$spec_file"
