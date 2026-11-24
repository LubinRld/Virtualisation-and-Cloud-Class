Le point d'entré est docker, la commande est nginx -g daemon off

L'image est figée, donc changer le HTML va rien changer tant qu'on rebuild pas. 

Si on ne met pas de user nonroot, de base le user est un root. 
