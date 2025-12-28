
# Failure possibility
def poss_f(msh,model=3):
    """model:   1 - Wang et al. 
                2 - Shi and Lu 
                3 - Proposed
    """
    possibility = 0
    membership = 0
    for t in range(len(msh[2])):
        LB=msh[0][t]
        UB=msh[1][t]
        if 0<LB:
            hf=-LB/UB
        if LB<=0 and 0<=UB:
            hf=-LB/(UB-LB)
            if LB==0 and UB==0:
                hf=0.5
        if UB<0:
            hf=1+UB/LB
        
        if model==3:
            d_alpha = msh[2][t]
        else:
            d_alpha = 1;
        if model==1:
            if UB>LB:
                hf = max(0,(UB-LB)-max(0,UB))/(UB-LB)
            else:
                if LB==0:
                    hf=1
                else:
                    hf = max(0,-LB/abs(LB))
        if model==0:
            if LB<=0:
                hf=1
            else:
                hf=0
                
        hf = hf*d_alpha
        membership = membership + d_alpha 
        possibility=possibility+hf
        
    #possibility=possibility/len(msh[2])
    possibility=possibility/membership
    
    return possibility