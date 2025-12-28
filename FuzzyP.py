# FuzzyP(fname,nvars,vmemb,NoL)
# fname     	- ten ham
# nvars     	- so luong bien mo
# vmemb     	- cacs bien mo tam giac, kich thuoc (nvars x 3)
# NoL       	- so lat cat thuc hien phan tich
# ----------------------------------------------------------------------
# mship     	- gia tri ham thuoc dau ra
# FE            - so lan phan tinh ham
#----------------------------------------------------------------------

import Grad
_del=1e-3    
def FuzzyP(fname,nvars,vmemb,NoL):
    
    XL = [vmemb[i][0] for i in range(len(vmemb))] 
    XM = [vmemb[i][1] for i in range(len(vmemb))]
    XR = [vmemb[i][2] for i in range(len(vmemb))]
    
    Xmin0=[XM[i] for i in range(nvars)]; 
    Xmax0=[XM[i] for i in range(nvars)];
    
    file=open('fuzzyP_result.txt','w')
    file.write('# Membership function:\n')
    
    # ------------------------------------------------------------------
    print('Running FuzzyP...')

    # Estimate gradient at nominal value
    Grd = Grad.GradSel(fname,XM,_del,2,range(nvars))
    G=Grd[0]
    minVal0=Grd[1]
    maxVal0=Grd[1]
    NFE=Grd[2];
    Id=Grd[3];    

    idn=Id[0]
    idm=Id[1]
    
    X1=[minVal0]
    X2=[maxVal0]
    Y=[1]

    alfa=1
    file.write(str(minVal0)+' '+str(maxVal0)+' '+str(alfa)+'\n\n')
    
    # Determine membership of output
    for jj in range(NoL):
        j=jj+1
        alfa = 1 - j*1/NoL;
        devL = [(XL[i]-XM[i])*j/NoL for i in range(nvars)]
        devR = [(XR[i]-XM[i])*j/NoL for i in range(nvars)]
        dev = [devL,devR];
    
        # Find optima
        Xmin = [XM[i] + dev[idn[i]][i] for i in range(nvars)]
        Xmax = [XM[i] + dev[idm[i]][i] for i in range(nvars)]

        minVal = fname(Xmin)
        if minVal > minVal0: 
            minVal = minVal0 
        else:
            minVal0 = minVal
            Xmin0=[Xmin[i] for i in range(nvars)]            
            
        maxVal = fname(Xmax)
        if maxVal < maxVal0: 
            maxVal = maxVal0
        else: 
            maxVal0 = maxVal
            Xmax0=[Xmax[i] for i in range(nvars)]            
            
        X1.append(minVal0) 
        X2.append(maxVal0)
        Y.append(alfa)
        
        NFE=NFE+2

        file.write(str(minVal0)+' '+str(maxVal0)+' '+str(alfa)+'\n')
        solmin='Xmin:\n'
        for i in range(nvars):
            solmin=solmin+' '+str(Xmin0[i])
        file.write(solmin+'\n')
        solmax='Xmax:\n'
        for i in range(nvars):
            solmax=solmax+' '+str(Xmax0[i])
        file.write(solmax+'\n\n')                        

    mship=[X1,X2,Y]

    file.write('NFE: '+str(NFE))
    file.close()
    
    return mship, NFE
#
def mshipplot(name,mship,ylabel='membership level',color='k',lb='membship function'):
    import matplotlib.pyplot as plt
    X1 = mship[0] 
    X2 = mship[1] 
    Y = mship[2]
    
    plt.plot(X1[::-1]+X2, Y[::-1]+Y, color,label=lb)
    plt.legend()

    plt.xlabel(name)
    plt.ylabel(ylabel)    