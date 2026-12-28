import java.util.*;
/** Fixed-size annealing using full lines. Mode 0 unrestricted, 1 diagonal, 2 half-turn. */
public class Even extends Grid{
 final Random rng;
 int[] a=new int[32],old=new int[32],elite=new int[32],trial=new int[32],options=new int[M];
 long[][] h=new long[33][W];
 int k,mode,gap,best=9999;
 Even(int size,int m,int seed){rng=new Random(seed);k=size;mode=m;gap=m==0?1:2;}
 int mirror(int p){return mode==1?p%N*N+p/N:M-1-p;}
 void swap(int i,int j){int t=a[i];a[i]=a[j];a[j]=t;}
 boolean add(int d,int p){
   if(!has(h[d],p))return false;
   a[d]=p;place(h[d+1],h[d],a,d,p);
   if(d==0)h[1][p>>6]&=~(1L<<p);
   return true;
 }
 boolean fill(int d,boolean axial){
   int n=list(h[d],options);
   while(n>0){
      int i=rng.nextInt(n),p=options[i];options[i]=options[--n];
      if(((p/N|p%N)&1)!=0)continue; if(mode==0)return add(d,p);
      int q=mirror(p);
      if(axial){if(p==q)return add(d,p);}
      else if(p<q && has(h[d],q) && add(d,p) && add(d+1,q))return true;
   }
   return false;
 }
 boolean restart(){
   reset(h[0]);int d=0;
   if(gap==2&&(k&1)!=0){if(!fill(d++,true))return false;}
   for(;d<k;d+=gap)if(!fill(d,false))return false;
   return true;
 }
 int improve(int score,double temp){
    int fixed=gap==2?k%2:0;
    boolean axis=fixed==1&&rng.nextInt(12)==0;
    int rem=axis?1:rng.nextInt(6)==0?gap*2:gap;
    if(axis)swap(0,k-1);
    else for(int z=0;z<rem;z+=gap){
      int b=fixed+rng.nextInt((k-fixed-z)/gap)*gap;
      for(int i=0;i<gap;i++)swap(b+i,k-gap-z+i);
    }
    int d=k-rem;
    System.arraycopy(a,d,old,d,rem);
    holes(a,d,h[d]);
    int low=M+1;
    for(int t=0;t<4;t++){
       if(!fill(d,axis))break;
       if(rem>gap&&!fill(d+gap,false))continue;
       int val=count(h[k]);
       if(val<low){low=val;System.arraycopy(a,d,trial,d,rem);}
    }
    if(low<score ||(low<=M&&rng.nextDouble()<Math.exp((score-low)/temp))){
      score=low;System.arraycopy(trial,d,a,d,rem);
    }else System.arraycopy(old,d,a,d,rem);
    if(axis)swap(0,k-1);
    return score;
 }
 void run(int rounds){
   int cur=0;
   for(int r=0;r<rounds;r++){
     if(r%4==0||best>900){while(!restart()){}cur=count(h[k]);}
     else {System.arraycopy(elite,0,a,0,k);cur=best;}
     for(int j=0;j<4000;j++){
       cur=improve(cur,(gap==1?2.0:3.6)*(1.03-j/4000.0));
       if(cur<best){
         best=cur;System.arraycopy(a,0,elite,0,k);show(a,k,best);
         if(best==0)return;
       }
     }
   }
   System.out.println("DONE best="+best);
 }
 public static void main(String[] args){new Even(Integer.parseInt(args[0]),Integer.parseInt(args[1]),Integer.parseInt(args[2])).run(Integer.parseInt(args[3]));}
}

