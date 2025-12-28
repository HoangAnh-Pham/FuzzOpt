# Find minimum of function using dDEmRao algorithms
# by Pham Hoang Anh, 2025
# Department of Structural Mechanics, 
# Hanoi University of Civil Engineering
# Email: anhph2@huce.edu.vn
# --------------------------------------------------------------------
import DiC
import numpy as np
import random
mm=1; # min-max variable: 1: min; -1: max
# --------------------------------------------------------------------
# Find minimum
def dDEmRao(fname,nvars,LB,UB,Ng,Tol,NP,F,CR,dic):
     
    prts = []; costvector = []; consvector = []; his = [];
    prtw = []; costvectorw = []; consvectorw = [];
    fitvector = [];
    NPw = round(NP/1)
    
    for i in range(NP):
        prtsi=[]; 
        for j in range(nvars):
            prtsi.append(random.uniform(LB[j],UB[j]))
        prts.append(prtsi); 
        fval, cval, fitness = mm*fname(prtsi)
        costvector.append(fval); 
        consvector.append(cval); 
        fitvector.append(fitness);

    neval = NP; dev = Tol
    no=1; nknnc=0; nsucc=0;
    
    print('Running DE...')
    while (no <= Ng) and (dev >= Tol):
    
        print('Iteration:',no)
        
        # ibest=costvector.index(min(costvector));
        # iworst=costvector.index(max(costvector));
        # fbest=costvector[ibest]
        # xbest=prts[ibest];
        # xworst=prts[iworst];
        
        ID=sorted(range(len(fitvector)), key=lambda i: fitvector[i])          
        costsort=[costvector[ID[i]] for i in range(NP)]
        conssort=[consvector[ID[i]] for i in range(NP)]
        prtssort=[prts[ID[i]] for i in range(NP)]
        fitssort=[fitvector[ID[i]] for i in range(NP)]
        
        fbest=costsort[0]; xbest=prtssort[0]; 
        xworst=prtssort[NP-1]
        
        costvector=[costsort[i] for i in range(NP)]
        consvector=[conssort[i] for i in range(NP)]
        fitvector=[fitssort[i] for i in range(NP)]
        prts=[prtssort[i] for i in range(NP)]    
        
        A=1; B=1;
        p = A*NP**(-B*(no-1)/(Ng-1));
        
        for k in range(NP):
           
            canidates = [i for i in range(NP)]; 
            canidates.remove(k);          
            random_index = random.sample(canidates,3)
                     
            r1 = random_index[0]
            r2 = random_index[1]
            r3 = random_index[2]
            
            b = random.sample([i for i in range(round(p*NP))],1)
            r1 = b[0]
            
            if fitvector[r2]<fitvector[r3]:
                d=1
            else:
                d=-1;
                
            offs = [];        
            r = random.sample(range(nvars),1); 
            for i in range(nvars):
                if (random.random() <= CR) or (i == r[0]):
                    offsi=prts[r1][i] + F*d*(prts[r2][i]-prts[r3][i]);
                    
                    if offsi < LB[i]:
                        offsi = (LB[i]+prts[k][i])/2
                    if offsi > UB[i]:
                        offsi = (UB[i]+prts[k][i])/2  
                else:
                    offsi=prts[k][i]
                offs.append(offsi)
                
            # Apply DiC         
            if dic=='DiC':
                evl = DiC.DiC(prts[k],offs,xbest,prts)
            else:
                evl = 1
                
            if evl>0:
                fval, cval, fitness = mm*fname(offs); neval = neval+1   
                if fitness <= fitvector[k]:
                    prts[k] = offs; 
                    costvector[k] = fval; 
                    consvector[k] = cval; 
                    fitvector[k] = fitness;    
                    if fitness<min(fitvector):
                        fbest=fval; 
                else:
                    nknnc = nknnc+1
                    if cval>0:
                        prtw.append(offs);
                        costvectorw.append(fval);
                        consvectorw.append(cval);

                        if len(prtw) > NPw:
                            rdi = random.randint(0, NPw)
                            del(prtw[rdi]);
                            del(costvectorw[rdi]);
                            del(consvectorw[rdi]);
                        
                # his.append(fbest) 
                
            # End of for k in range(NP)        
        
        his.append([no,fbest,neval,neval]) 
        
        dev=abs(np.mean(costvector)/fbest-1)
        
        no = no + 1
        # End of while
        
    return xbest, fbest, neval, neval, np.array(his), nknnc, nsucc
# -------------------------------------------------------------------- 
