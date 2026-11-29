# Deployments

A Deployment keeps a chosen number of identical Pods running. You declare the desired state, for example "three replicas of this container image", and the Deployment controller works continuously to make the cluster match it.

If a Pod crashes or its node disappears, the Deployment creates a new Pod to get back to the desired replica count.

To release a new version, you change the container image in the Deployment. By default it performs a rolling update: it starts new Pods a few at a time and removes old ones only after the new ones are ready, so the application keeps serving traffic during the update.

Two settings control the pace of a rolling update. maxSurge is how many extra Pods may exist above the desired count during the update. maxUnavailable is how many Pods may be missing below it.

If a release goes wrong, you can roll back to the previous version with kubectl rollout undo. Kubernetes keeps a history of earlier versions for this purpose.

You can scale a Deployment by changing its replicas field or by running kubectl scale. A HorizontalPodAutoscaler can also change the replica count automatically based on CPU usage or custom metrics.
