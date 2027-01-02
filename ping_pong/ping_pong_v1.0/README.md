## Ping pong v1.0 app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

-------------------------------------------------------------

Linux-side Operations:

1. Built using the Python

```text
2. k3d cluster create log_output_v3.0 --port 8082:30080@agent:0 -p 8081:80@loadbalancer --agents 2

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t log_output:v3 "https://github.com/TenriEx/KubernetesSubmissions.git#main:ping_pong/ping_pong_v1.0/log_output"  

6. docker build -t ping_pong:v1 "https://github.com/TenriEx/KubernetesSubmissions.git#main:ping_pong/ping_pong_v1.0/ping_pong"

7. k3d image import log_output:v3 ping_pong:v1 -c log_output_v3.0

8. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/ping_pong/ping_pong_v1.0/manifests/log-output-deployment.yaml

9. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/ping_pong/ping_pong_v1.0/manifests/log-output-service.yaml

10. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/ping_pong/ping_pong_v1.0/manifests/ping-pong-deployment.yaml

11. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/ping_pong/ping_pong_v1.0/manifests/ping-pong-service.yaml

12. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/ping_pong/ping_pong_v1.0/manifests/ingress.yaml

13. kubectl get deploy

14. kubectl get svc,ing

15. kubectl get pods  

16. kubectl logs -f <pods-name> 
```
-------------------------------------------------------------
Windows-side Operations:
```text
17. ssh -N -L 8081:127.0.0.1:8081 <username>@<server-ip>       # Establish an SSH tunnel to forward local port 8081 to port 8081 on the remote server via PowerShell.

18. http://localhost:8081/                                     # Access via a browser.

19. http://localhost:8081/pingpong                             # Access via a browser.
```
-------------------------------------------------------------
```text
20. k3d cluster stop
```
