## Log output app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

1. Built using the Python

2. k3d cluster create log_output -a 2 

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t log_output:v1 "https://github.com/TenriEx/KubernetesSubmissions.git#main:Log_output"  

6. kubectl create deployment log_output --image=log_output:v1  

7. k3d image import log_output:v1 -c log_output  

8. kubectl get pods  

9. kubectl logs -f  `<pods-name>`  

10. k3d cluster stop
