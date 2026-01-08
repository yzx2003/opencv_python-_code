#定义顶点
v_name=("AB", "AC", "AD","BA", "BC", "BD","DA", "DB",\
          "DC", "EA", "EB", "EC", "ED")
v_vlue=[0,0,0,0,0,0,0,0,0,0,0,0,0]
#定义边集
e = ((0, 0, 0, 0, 1, 1, 1, 0, 0, 1, 0, 0, 0), \
       (0, 0, 0, 0, 0, 1, 1, 1, 0, 1, 1, 0, 0), \
       (0, 0, 0, 0, 0, 0, 0, 0, 0, 1, 1, 1, 0), \
       (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), \
       (1, 0, 0, 0, 0, 0, 0, 1, 0, 0, 1, 0, 0), \
       (1, 1, 0, 0, 0, 0, 1, 0, 0, 0, 1, 1, 0), \
       (1, 1, 0, 0, 0, 1, 0, 0, 0, 0, 1, 1, 0), \
       (0, 1, 0, 0, 1, 0, 0, 0, 0, 0, 0, 1, 0), \
       (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), \
       (1, 1, 1, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0), \
       (0, 1, 1, 0, 1, 1, 1, 0, 0, 0, 0, 0, 0), \
       (0, 0, 1, 0, 0, 1, 1, 1, 0, 0, 0, 0, 0), (0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0, 0))

def GCP():
    cnt_color=1
    cnt_v=0
    for i in range(0,13):
        if cnt_v>12:break
        flag=1
        if v_vlue[i]==0:
            v_vlue[i]=cnt_color
            print("第 %d 种颜色：%s " % (cnt_color,v_name[i]))
            cnt_v+=1
            for j in range(1,13):
                if cnt_v > 12: break
                flag = 1
                if(e[i][j]==0 and v_vlue[j]==0):  #不相邻且没有着色结点j
                    for h in range(0,13):   #考察与j相邻的顶点是否着有相同的颜色
                        if e[j][h]==1 and v_vlue[h]==cnt_color:  #若有，则j不能着色，相邻同色不行
                            flag=0
                    if(flag==1):  #没有相邻且涂同一颜色的结点，可以给j着色
                        v_vlue[j]=cnt_color
                        print(" %s " % v_name[j])
                        cnt_v += 1
             #用一种颜色能涂都涂完，贪心
            cnt_color+=1
            print("\n")

    return cnt_color - 1

if __name__ == '__main__':
    nColors = GCP()
    print("GCP, total colors: %d \n" % nColors);

