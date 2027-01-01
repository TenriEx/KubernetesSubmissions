## Todo v5.0 app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

-------------------------------------------------------------

Linux-side Operations:

1. Built using the Python  
```text
2. k3d cluster create todo_app_v5.0 --port 8082:30080@agent:0 -p 8081:80@loadbalancer --agents 2

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t todo_app:v5 "https://github.com/TenriEx/KubernetesSubmissions.git#main:the_project/todo_app_v5.0"  

6. k3d image import todo_app:v5 -c todo_app_v5.0

7. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v5.0/manifests/deployment.yaml 

8. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v5.0/manifests/service.yaml

9. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v5.0/manifests/ingress.yaml

10. kubectl get svc,ing

10. kubectl get pods  

11. kubectl logs -f <pods-name> 

```
-------------------------------------------------------------
Windows-side Operations:
```text
12. ssh -N -L 8081:127.0.0.1:8081 <username>@<server-ip>       # Establish an SSH tunnel to forward local port 8081 to port 8081 on the remote server via PowerShell.

13. http://localhost:8081/                                     # Access via a browser.
```
-------------------------------------------------------------
```text
14. k3d cluster stop
```
