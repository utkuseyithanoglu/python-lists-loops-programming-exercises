the_bools = [0,1,0,0,1,1,1,0,0,1,0,1,1,0,0,0,0,0,0,0,0,1,0,0,0,0,1]
def hayatımın_aşkı(zsy):
    if zsy==0:
        zsy="woko"
    elif zsy==1:
        zsy="wiki"
    return zsy
new_list=list(map(hayatımın_aşkı,the_bools))
print(new_list)
    
# Your code here

