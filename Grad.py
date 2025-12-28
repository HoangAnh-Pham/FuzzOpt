# Gradient estimation
import numpy as np

def GradSel(fun,x0,_del,no,varid):

    nvars = len(x0)
    idn = [0 for i in range(nvars)]
    idm = [0 for i in range(nvars)]
    g = [0 for i in range(nvars)]
    
    delta=[x0[i]*_del for i in range(nvars)]

    f0 = fun(x0); 
    
    Neval = 1
    
    for ii in zip(varid):
        i=ii[0]
        if x0[i] == 0:
            # avoids delta(i) = 0 (**arbitrary value**)
            delta[i] = 1e-12

        # recovers original x0
        u = [x0[j] for j in range(nvars)];
        
        u[i] = x0[i] + delta[i] 
        # fun(x0(i-1), x0(i)+delta(i), x0(i+1), ...)
        f1 = fun(u) 
        
        if no==2:
            u[i] = x0[i] - delta[i]
            # fun(x0(i-1), x0(i)-delta(i), x0(i+1), ...)
            f2 = fun(u)
        if no==1:
            f2 = f0
    
        # partial derivatives in column vector
        g[i] = (f1 - f2) / (no * delta[i])

        if np.sign(g[i]) > 0:
            idn[i]=0
            idm[i]=1
        else:
            idn[i]=1
            idm[i]=0

        Neval = Neval + no

    # Determine id
    Id = [idn, idm]; 
    return [g, f0, Neval, Id]