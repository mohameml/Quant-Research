import numpy as np 
import matplotlib.pyplot as plt 
from  scipy.stats  import norm 
from scipy.optimize import brentq



# === Black-Scholes Call ===
def bs_call_price(S, K, T, sigma, r=0.0):
    d1 = (np.log(S/K) + (r + 0.5 * sigma**2)*T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    return S*norm.cdf(d1) - K*np.exp(-r*T)*norm.cdf(d2)


def compute_imp_vol(C_mkt , S , K ,T , r=0.0):
    func = lambda sigma : bs_call_price(S , K, T , sigma , r) - C_mkt
    try : 
        return brentq(func , 1e-4 , 3.0)
    except : 
        return np.nan 







# === Paramètres ===
S = 100       # spot
T = 1.0       # maturité
r = 0.0       # taux sans risque
K_list = np.linspace(70, 130, 50)

C_mkt = 110

imp_vol_list = [compute_imp_vol(C_mkt  , S , K , T , r) for K in K_list]


# === Affichage ===
plt.figure(figsize=(8,5))
plt.plot(K_list, imp_vol_list, label="Volatilité implicite")
plt.xlabel("Strike (K)")
plt.ylabel("Volatilité implicite")
plt.title("Smile de volatilité (simulé)")
plt.grid(True)
plt.legend()
plt.show()


