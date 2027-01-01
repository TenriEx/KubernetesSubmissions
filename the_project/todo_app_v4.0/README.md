## Todo v3.0 app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

-------------------------------------------------------------

Linux-side Operations:

1. Built using the Python  
```text
2. k3d cluster create todo_app_v3.0 -a 2

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t todo_app:v3 "https://github.com/TenriEx/KubernetesSubmissions.git#main:the_project/todo_app_v3.0"  

6. k3d image import todo_app:v3 -c todo_app_v3.0

7. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v3.0/manifests/deployment.yaml 

8. kubectl get pods  

9. kubectl logs -f <pods-name> 

10. kubectl port-forward <pods-name> 3003:3000
```
-------------------------------------------------------------
Windows-side Operations:
```text
11. ssh -N -L 3003:127.0.0.1:3003 <username>@<server-ip>       # Establish an SSH tunnel to forward local port 3003 to port 3003 on the remote server via PowerShell.

12. http://localhost:3003                                      # Access via a browser.
```
-------------------------------------------------------------
```text
13. k3d cluster stop
```
