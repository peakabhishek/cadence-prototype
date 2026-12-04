import numpy as np
def components(mask):
    """4-connected components of a boolean array; returns sorted areas."""
    h,w=mask.shape; seen=np.zeros_like(mask,bool); areas=[]
    for y in range(h):
        for x in range(w):
            if mask[y,x] and not seen[y,x]:
                st=[(y,x)]; seen[y,x]=True; n=0
                while st:
                    cy,cx=st.pop(); n+=1
                    for dy,dx in ((1,0),(-1,0),(0,1),(0,-1)):
                        ny,nx=cy+dy,cx+dx
                        if 0<=ny<h and 0<=nx<w and mask[ny,nx] and not seen[ny,nx]: seen[ny,nx]=True; st.append((ny,nx))
                areas.append(n)
    return sorted(areas,reverse=True)
