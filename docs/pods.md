# Pods

A Pod is the smallest unit you can deploy in Kubernetes. It wraps one or more containers that always run together on the same node.

Containers in the same Pod share a network namespace, so they reach each other on localhost and share one IP address. They can also share storage volumes mounted into the Pod.

Most Pods run a single container. A second container is added only when it is tightly coupled to the first, for example a sidecar that ships the main container's logs.

Pods are disposable. If a node fails, its Pods are not repaired or moved. Instead, a controller such as a Deployment notices the loss and creates replacement Pods somewhere else. Each replacement gets a new name and a new IP address.

You rarely create Pods by hand. You describe the Pods you want in a higher-level object, such as a Deployment or a Job, and let Kubernetes create and manage them.

A Pod moves through phases: Pending while it is being scheduled and its images are pulled, Running once at least one container has started, and Succeeded or Failed when all containers have exited.
