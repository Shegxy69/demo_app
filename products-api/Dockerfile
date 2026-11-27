# syntax=docker/dockerfile:1
# =============================================================================
# products-api: production image: products API (Flask)
# Target: Kubernetes. Health is owned by K8s liveness/readiness probes, so this
# image deliberately has no HEALTHCHECK (Kubernetes ignores it anyway).
# Build:  docker build -t ewebapp/products-api:<VERSION> ./products-api   (or: docker compose build products-api)
# =============================================================================

# -----------------------------------------------------------------------------
# IMAGE VERSION (Semantic Versioning: MAJOR.MINOR.PATCH)
# Bump this whenever you change this service, then rebuild:
#   PATCH 2.0.1 = bug/security fix   MINOR 2.1.0 = new feature (compatible)
#   MAJOR 3.0.0 = breaking change (e.g. base OS switch, API change)
# Stamped into the image as the org.opencontainers.image.version label.
# Keep compose.yaml's default tag for this service in sync
# (scripts/check-versions.sh fails if they differ).
# History: 1.0.0 = python slim + HEALTHCHECK, 2.0.0 = alpine, no HEALTHCHECK
# -----------------------------------------------------------------------------
ARG VERSION=2.0.0

# Base image: pinned by tag AND digest on each FROM line below. The tag is
# human-readable, the digest guarantees every build uses the exact same bytes.
# Written literally (not via ARG) so Dependabot can detect and bump it; keep
# both FROM lines identical.

# -----------------------------------------------------------------------------
# Stage 1: builder: install dependencies into an isolated virtualenv.
# Nothing from this stage reaches the final image except /opt/venv.
# -----------------------------------------------------------------------------
FROM python:3.13.18-alpine3.24@sha256:9ef1a599f863231c3d91e941389bfdc4a2d6070557243d54df1a4e57015b960e AS builder

ENV PIP_NO_CACHE_DIR=1 \
    PIP_DISABLE_PIP_VERSION_CHECK=1 \
    PIP_ROOT_USER_ACTION=ignore \
    PYTHONDONTWRITEBYTECODE=1

# venv without pip inside it: the runtime image gets no package manager.
RUN python -m venv --without-pip /opt/venv

COPY requirements.lock /tmp/requirements.lock

# --require-hashes : refuse any package whose sha256 doesn't match the lockfile
# --no-deps        : install exactly what is locked, never resolve extras
# --only-binary    : wheels only (musllinux wheels on Alpine), no source builds,
#                    so no compiler / build-base is ever needed
RUN pip --python /opt/venv/bin/python install \
        --require-hashes --no-deps --only-binary=:all: \
        -r /tmp/requirements.lock

# -----------------------------------------------------------------------------
# Stage 2: runtime: minimal, non-root, read-only friendly.
# -----------------------------------------------------------------------------
FROM python:3.13.18-alpine3.24@sha256:9ef1a599f863231c3d91e941389bfdc4a2d6070557243d54df1a4e57015b960e AS runtime

# Re-declare to bring the global VERSION into this stage.
ARG VERSION

LABEL org.opencontainers.image.title="products-api" \
      org.opencontainers.image.description="ewebapp products API (Flask)" \
      org.opencontainers.image.version="${VERSION}" \
      org.opencontainers.image.base.name="docker.io/library/python:3.13.18-alpine3.24"

ENV PATH="/opt/venv/bin:${PATH}" \
    PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1 \
    WEB_CONCURRENCY=2

# - apk upgrade: apply Alpine security fixes released after the base image was
#   built (closes fixable OS CVEs between base-image releases). --no-cache
#   leaves no package index behind.
# - Remove pip from the runtime image (nobody should install packages at runtime).
# - Create a dedicated, unprivileged system user with a fixed numeric UID/GID
#   (lets K8s runAsNonRoot verify it), no shell and no home directory.
RUN apk upgrade --no-cache \
 && python -m pip uninstall --yes --root-user-action=ignore pip \
 && addgroup -S -g 10001 app \
 && adduser -S -D -H -u 10001 -G app -h /nonexistent -s /sbin/nologin app

WORKDIR /app

# Dependencies first, app code last -> code changes don't invalidate the
# dependency layer. Files stay owned by root, so the app user can read but
# never modify its own code.
COPY --from=builder /opt/venv /opt/venv
COPY app.py ./

# Numeric USER so Kubernetes' runAsNonRoot check can verify it without
# resolving names.
USER 10001:10001

EXPOSE 5002

# gunicorn (production WSGI server) instead of Flask's dev server.
# Worker count comes from $WEB_CONCURRENCY (gunicorn reads it natively).
# --worker-tmp-dir /dev/shm: heartbeat files go to RAM, so the container can
# run with readOnlyRootFilesystem: true.
# Exec form: gunicorn is PID 1 and receives SIGTERM directly from the kubelet
# -> graceful shutdown within terminationGracePeriodSeconds.
CMD ["gunicorn", \
     "--bind", "0.0.0.0:5002", \
     "--worker-tmp-dir", "/dev/shm", \
     "--timeout", "30", \
     "--graceful-timeout", "25", \
     "--keep-alive", "5", \
     "--max-requests", "1000", \
     "--max-requests-jitter", "100", \
     "--access-logfile", "-", \
     "--error-logfile", "-", \
     "app:app"]
