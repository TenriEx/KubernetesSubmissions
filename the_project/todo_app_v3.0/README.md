## Todo v2.0 app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

1. Built using the Python  

2. k3d cluster create todo_app_v2.0 -a 2

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t todo_app:v2 "https://github.com/TenriEx/KubernetesSubmissions.git#main:the_project/todo_app_v2.0"  

6. k3d image import todo_app:v2 -c todo_app_v2.0

7. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/the_project/todo_app_v2.0/manifests/deployment.yaml 

8. kubectl get pods  

9. kubectl logs -f  `<pods-name>`  

10. k3d cluster stop
