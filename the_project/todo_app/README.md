## Todo app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

1. Built using the Python  

2. k3d cluster create todo_app -a 2

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t todo_app:v1 "https://github.com/TenriEx/KubernetesSubmissions.git#main:the_project/todo_app"  

6. kubectl create deployment todo_app --image=todo_app:v1  

7. k3d image import todo_app:v1 -c todo_app  

8. kubectl get pods  

9. kubectl logs -f  `<pods-name>`  

10. k3d cluster stop
