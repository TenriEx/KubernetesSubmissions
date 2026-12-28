## Log output app

Test OS: RHEL-10
Programming Language: Python

Follow these steps to perform the test:

1.Built using the Python\n 
2.k3d cluster start\n
3.docker build -t log_output:v1 "https://github.com/TenriEx/KubernetesSubmissions.git#main:Log_output"\n
4.kubectl create deployment log_output --image=log_output:v1\n
5.k3d cluster list\n
6.k3d image import log_output:v1 -c log_output\n
7.kubectl get pods\n
8.kubectl logs -f  <pods-name>\n
9.k3d cluster stop
