Chemin navigateur -> application

Navigateur -> kubectl
kubectl -> serveur API
Serveur API -> pod

supprimer le replica entraine une creation d'un autre. 

Navigateur -> kubectl
kubectl -> serveur API
Serveur API -> Service kuard-replica
Service -> (Parmis les 3, il en prends 1)

Quand je passe KUAR à fail, au bout d'un moment, le pod est restart et repasse en succeed. 

avec kubectl describe pod kuard-liveness-request-limit, on peut avoir QoS Class : Guaranteed

Quand on alloue 500 MiB de mémoire, on tue le pod et on a 
kuard-liveness-request-limit   0/1     OOMKilled   1          13m

La limite de mémoire du conteneur a été dépassé, et donc le pod à été tué. 


