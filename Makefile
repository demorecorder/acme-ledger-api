DOCKERHUB_USER ?= demorecorder
TAG ?= baseline
IMAGE := $(DOCKERHUB_USER)/acme-ledger-api:$(TAG)

test:
	python -m pytest -v

build:
	docker buildx build --load -t $(IMAGE) .
	docker images $(DOCKERHUB_USER)/acme-ledger-api
	docker inspect --format '{{.Config.User}}' $(IMAGE)

staging-up:
	docker pull --platform linux/amd64 $(IMAGE)
	IMAGE_TAG=$(TAG) DOCKERHUB_USER=$(DOCKERHUB_USER) DOCKER_DEFAULT_PLATFORM=linux/amd64 docker compose -f compose.staging.yml up -d --wait
	docker compose -f compose.staging.yml ps

staging-down:
	docker compose -f compose.staging.yml down
