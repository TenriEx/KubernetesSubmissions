## Log output app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

1. Built using the Python  

2. k3d cluster start  

3. docker build -t log_output:v1 "https://github.com/TenriEx/KubernetesSubmissions.git#main:log_output"  

4. kubectl create deployment log_output --image=log_output:v1  

5. k3d cluster list  

6. k3d image import log_output:v1 -c log_output  

7. kubectl get pods  

8. kubectl logs -f  <pods-name>  

9. k3d cluster stop
