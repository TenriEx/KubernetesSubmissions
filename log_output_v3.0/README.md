## Log output v2.0 app

Test OS: RHEL-10 (Linux)  
Programming Language: Python  


The program was tested using the following steps:

1. Built using the Python

2. k3d cluster create log_output_v2 -a 2 

3. k3d cluster list 

4. k3d cluster start  

5. docker build -t log_output:v2 "https://github.com/TenriEx/KubernetesSubmissions.git#main:log_output_v2.0"  

6. k3d image import log_output:v2 -c log_output_v2

7. kubectl apply -f https://raw.githubusercontent.com/TenriEx/KubernetesSubmissions/main/log_output_v2.0/manifests/deployment.yaml

8. kubectl get pods  

9. kubectl logs -f  `<pods-name>`  

10. k3d cluster stop
