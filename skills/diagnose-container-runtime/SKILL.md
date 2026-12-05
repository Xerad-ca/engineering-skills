---
name: diagnose-container-runtime
description: Diagnose a container that fails to pull, start, accept traffic, persist files, or access a dependency. Use for image, networking, mount, or runtime identity failures in Docker, Compose, and Kubernetes.
---

# Diagnose Container Runtime

1. Record the original operation, caller, environment, configured image reference, and time. Record the running image ID or digest if available. Collect the exit reason, events, and relevant logs before a restart. For a restarting pod, inspect the previous container's logs.
2. For a pull failure, check the image reference, target platform, and pull identity. For a startup failure, compare the effective entry point, arguments, installed dependencies, mounts, and memory limit to the application's requirements. If a dependency only exists on the CI host, exercise the built image in isolation.
3. For a routing failure, test each hop from its caller. Check DNS, listener binding, proxy route, and the mapped port. In Kubernetes, inspect Service selectors and ready endpoints. For missing files, inspect mount paths, permissions, and backing storage. For cloud access failures, identify the runtime principal, resource, and denied operation before changing IAM. Keep credential values out of diagnostics.
4. Identify the first failing hop. For diagnosis, report the observation that isolates it and the smallest proposed correction. When a fix is in scope, verify from the original caller using a read-only probe or isolated fixture for operations with side effects.

**Example.** With a Compose mapping of `8100:9000`, probe `localhost:8100` from the host and `api:9000` from a peer container. If both pass, trace the browser's request through the public proxy.
