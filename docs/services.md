# Services

Pods come and go, and each new Pod gets a new IP address, so clients cannot rely on Pod IPs. A Service solves this by giving a group of Pods one stable name and IP address.

A Service picks its Pods with a label selector. Any running Pod whose labels match the selector receives traffic, and the Service spreads requests across those Pods.

There are several types of Service. ClusterIP, the default, is reachable only from inside the cluster. NodePort opens the same port on every node so traffic from outside can reach the Service. LoadBalancer asks the cloud provider for an external load balancer that forwards to the Service.

Inside the cluster, Services are found through DNS. A Service named web in the namespace shop can be reached at web.shop.svc.cluster.local, or simply at web from Pods in the same namespace.

A Service only sends traffic to Pods that pass their readiness probe. This is how a rolling update avoids sending requests to Pods that are still starting up.
