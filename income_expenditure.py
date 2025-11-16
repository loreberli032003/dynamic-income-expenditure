# -*- coding: utf-8 -*-
"""
Created on Sun Nov 16 19:44:27 2025

@author: loreb
"""





import numpy as np
import matplotlib.pyplot as plt

def IE(N, x0, A, epsilon, phi):
    
    x=np.zeros(N)  # questa riga è un vettore con 20 zeri, [0,0,0,0,0]
    x[0]=x0       #cambia il primo zero con X0, difatti abbiamo indicato come indice
    #X0=10.000 è il reddito/produzione di partenza, prima che inizi il processo di aggiustamento dinamico, verso l'eq Y=A/(1-epsilon)
    #indica“da dove parte l’economia” prima che entri in gioco il meccanismo di aggiustamento governato da 𝜙
    #Se X0 è molto vicino a Y_eq --> il sistema si aggiusta subito
    #SE X0 è molto lontano da Y_eq -->il coweb mostrerà un percorso più lungo (a gradini più ampi), e si vedrà se la convergenza è monotona, oscillatoria o instabile a seconda del valore di 𝜙  
    #Y_eq= 31.915
    #il sistema parte molto sotto il livello di equilibro, difatti produzione=1.000 e l'equilibrio è 31.915
    #Di conseguenza, nel cobweb si vedrà che la produzione crescerà gradualmente (con andamento monotono o oscillatorio a seconda del valore di 𝜙) fino ad avvicinarsi a Y_eq
    

    Y = np.linspace(0, 50000, 5) #Yo=10.000 è la produzione iniziale
    Z = A + epsilon * Y
    
    Y_eq= A/ (1-epsilon)
    
    plt.plot(Y, Z, color="black", label=r"$Z(Y)$")  #linea della domanda aggregata 
    plt.plot(Y, Y, label="bisettrice") #Z=Z
    plt.xlabel("reddito")
    plt.ylabel("spesa")  #Z è la spesa
    plt.axvline(Y_eq, color="violet", linestyle="--")
    plt.title("Modello reddito-spesa dinamico")
    plt.axhline(color='black', lw=0.5)
    plt.axvline(color='black', lw=0.5)
    plt.legend()
   
    
    for t in range(N-1):
        # Update rule: Y_{t+1} = Y_t + phi*(Z(Y_t) - Y_t)
        x[t+1] = x[t] + phi*(A + epsilon*x[t] - x[t])
        
        # Vertical segment: (Y_t, Y_t) -> (Y_t, Y_{t+1})
        plt.plot([x[t], x[t]], [x[t], x[t+1]], color='blue') #ex:(0.2, 0.2)  →  (0.2, 0.32) 
        # Horizontal segment: (Y_t, Y_{t+1}) -> (Y_{t+1}, Y_{t+1})
        plt.plot([x[t], x[t+1]], [x[t+1], x[t+1]], color='red')
        
    plt.show()  #questi comandi devono essere fuori dal ciclo for, ma dentro "def IE"
    
    
        
    plt.plot(x) #disegnerà una curva crescente che mostra come il reddito passa da 10.000 al valore di equilibrio 31.915.
    plt.show() #In pratica vedi l’aggiustamento dinamico del reddito nel tempo, verso il punto stazionario che sarebbe l'equilibrio
    return x
    
IE(20,10000,15000,0.53,2)  #2 è il valore del phi
        
#Monotona: 0<𝜙<2.12770
#Oscillatoria: 2.1277<𝜙<4.2553
#Instabile: 𝜙≤0 oppure 𝜙>4.2553

#I segmenti blu verticali + rossi orizzontali sono il percorso dinamico che segue la produzione Xt periodo dopo periodo
#La linea verticale porta il punto sulla curva 𝑍(𝑌) significa che il reddito iniziale genera una certa domanda aggregata
#Z(Y): significa che il reddito iniziale genera una certa domanda aggregata
#La linea orizzontale proietta quel valore di domanda sulla bisettrice Y=Z significa che la domanda diventa il reddito del periodo successivo Xt+1
#Ripeti il processo: così si costruisce la “ragnatela” che ti mostra come evolve l’economia nel tempo

#Quindi i gradini sono i passi di aggiustamento del reddito nel tempo.
#Se ne vedono tanti quando la convergenza è lenta (φ piccolo) o oscillatoria (φ medio-alto).

#Il ciclo serve a simulare l’evoluzione dinamica del reddito nel tempo.
#per sapere 𝑌1 serve Y0, per sapere Y2 serve Y1 e così via
#il vettore "x" serve per memorizzare tutta la serie storica dei redditi calcolati.
#x=np.zeros(N) -->crea un vettore di N zeri, “spazio vuoto” pronto ad essere riempito
#x[0]=x0 -->metti il reddito iniziale.
#Ad ogni iterazione del ciclo calcoli il nuovo reddito e lo salvi nel vettore.
#Alla fine del ciclo, dentro "x" ci sono tutti i valori di reddito periodo per periodo:



