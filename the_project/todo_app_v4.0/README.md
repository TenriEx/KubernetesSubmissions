## Todo v4.0 app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

-------------------------------------------------------------

Linux-side Operations:

1. Built using the Python  
```text
2. k3d cluster create todo_app_v4.0 --port 8082:30080@agent:0 -p 8081:80@loadbalancer --agents 2

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t todo_app:v4 "https://github.com/TenriEx/KubernetesSubmissions.git#main:the_project/todo_app_v4.0"  

6. k3d image import todo_app:v4 -c todo_app_v4.0

7. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v4.0/manifests/deployment.yaml 

8. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v4.0/manifests/nodeport_service.yaml

9. kubectl get services

10. kubectl get pods  

11. kubectl logs -f <pods-name> 

12. kubectl port-forward <pods-name> 3003:3000
```
-------------------------------------------------------------
Windows-side Operations:
```text
13. ssh -N -L 8082:127.0.0.1:8082 <username>@<server-ip>       # Establish an SSH tunnel to forward local port 8082 to port 8082 on the remote server via PowerShell.

14. http://localhost:8082                                      # Access via a browser.
```
-------------------------------------------------------------
```text
15. k3d cluster stop
```
